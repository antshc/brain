#!/usr/bin/env python3
"""Report the answer-state of a pull request's review discussion.

Read-only. Fetches every review thread on a PR, drops the resolved ones, and asks one
question per remaining thread: is its *last* comment authored by the acting user?

  - yes  -> `answered`: this run has nothing to add to it.
  - no   -> `pending`: someone is waiting on a reply.
             `first-pass`  - the acting user has never commented in the thread.
             `follow-up`   - the acting user replied and someone commented after that.

An acting user's own last comment containing `fix!:` bypasses the `answered` state — it's
treated as a self-note that still needs work, not as an answer already given.

The whole discussion coming back `answered` is what makes the calling skill rerunnable:
the run stops at the gate without reading a single comment body.

Comments still attached to an unsubmitted (`PENDING`) review are ignored entirely, so
draft-only activity never makes a thread pending and never reopens an already-answered one.

Usage:
    python3 pr_discussion_state.py <PR URL | owner/repo#N> [--json-out PATH] [--pretty]

Output is one JSON object on stdout carrying `action` ("skip" | "proceed" | "stop"),
the counts, and the pending threads with their comments and source anchors.
Exit 0 for "skip" and "proceed", 1 for "stop" and for any failure.

Requires `gh` on PATH, authenticated against the PR's host.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Literal, TypedDict

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    __package__ = "github"

from .shared.json_fields import (
    JsonObject,
    decode_json,
    object_at,
    optional_type,
    require_object,
    require_objects,
    require_type,
)

PR_URL_RE = re.compile(
    r"^https?://[^/]+/(?P<owner>[^/]+)/(?P<repo>[^/]+)/pull/(?P<number>\d+)"
)
PR_SHORT_RE = re.compile(r"^(?P<owner>[^/\s]+)/(?P<repo>[^/#\s]+)#(?P<number>\d+)$")
FIX_KEYWORD_RE = re.compile(r"fix!:")

THREADS_QUERY = """
query($owner: String!, $repo: String!, $number: Int!, $cursor: String) {
  repository(owner: $owner, name: $repo) {
    pullRequest(number: $number) {
      reviewThreads(first: 50, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          isResolved
          isOutdated
          path
          line
          startLine
          originalLine
          originalStartLine
          diffSide
          comments(first: 100) {
            totalCount
            pageInfo { hasNextPage }
            nodes { id author { login } body createdAt diffHunk pullRequestReview { state } }
          }
        }
      }
    }
  }
}
"""


class GhError(RuntimeError):
    pass


class _Anchor(TypedDict):
    path: str
    startLine: int | None
    line: int | None
    side: str | None
    basis: Literal["current", "original", "unknown"]


class _Comment(TypedDict):
    id: str
    author: str | None
    body: str
    createdAt: str | None


class _ThreadSummary(TypedDict):
    id: str
    anchor: _Anchor
    isOutdated: bool
    commentCount: int
    truncated: bool
    lastAuthor: str | None
    lastCommentAt: str | None
    state: Literal["answered", "pending"]


class _ThreadState(_ThreadSummary, total=False):
    mode: Literal["follow-up", "first-pass"]
    diffHunk: str | None
    comments: list[_Comment]
    myLastReply: _Comment
    newComments: list[_Comment]


class _PullRequestRef(TypedDict):
    owner: str
    repo: str
    number: int
    url: str | None


class _AnsweredThread(TypedDict):
    id: str
    path: str
    lastAuthor: str | None


class DiscussionState(TypedDict, total=False):
    pr: _PullRequestRef
    actingLogin: str
    prState: str | None
    isDraft: bool | None
    headRef: str | None
    baseRef: str | None
    action: Literal["stop", "skip", "proceed"]
    reason: str
    counts: dict[str, int]
    threads: list[_ThreadState]
    answeredThreads: list[_AnsweredThread]


def run_gh(args: list[str]) -> str:
    proc = subprocess.run(["gh", *args], capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise GhError(
            f"gh {' '.join(args)} failed ({proc.returncode}): {proc.stderr.strip()}"
        )
    return proc.stdout


def parse_pr_ref(raw: str) -> tuple[str, str, int]:
    match = PR_URL_RE.match(raw.strip()) or PR_SHORT_RE.match(raw.strip())
    if not match:
        raise ValueError(
            f"cannot parse {raw!r} — expected https://host/owner/repo/pull/N or owner/repo#N"
        )
    return match["owner"], match["repo"], int(match["number"])


def acting_login() -> str:
    return run_gh(["api", "user", "-q", ".login"]).strip()


def pr_metadata(owner: str, repo: str, number: int) -> JsonObject:
    out = run_gh(
        [
            "pr",
            "view",
            str(number),
            "--repo",
            f"{owner}/{repo}",
            "--json",
            "headRefName,baseRefName,state,isDraft,url,author",
        ]
    )
    return require_object(decode_json(out), "pull request metadata")


def fetch_threads(owner: str, repo: str, number: int) -> list[JsonObject]:
    threads: list[JsonObject] = []
    cursor: str | None = None
    while True:
        args = [
            "api",
            "graphql",
            "-f",
            f"query={THREADS_QUERY}",
            "-f",
            f"owner={owner}",
            "-f",
            f"repo={repo}",
            "-F",
            f"number={number}",
        ]
        if cursor:
            args += ["-f", f"cursor={cursor}"]
        page = require_object(decode_json(run_gh(args)), "review threads response")
        if page.get("errors"):
            raise GhError(f"GraphQL errors: {json.dumps(page['errors'])}")
        connection = object_at(
            page, "data", "repository", "pullRequest", "reviewThreads"
        )
        threads.extend(require_objects(connection["nodes"], "review thread nodes"))
        page_info = object_at(connection, "pageInfo")
        if not require_type(page_info["hasNextPage"], bool, "hasNextPage"):
            return threads
        cursor = require_type(page_info["endCursor"], str, "endCursor")
        if not cursor:
            raise GhError(
                "More review threads were reported without a pagination cursor"
            )


def resolve_anchor(thread: JsonObject) -> _Anchor:
    """Where the thread points in source, falling back to the pre-outdating position."""
    path = require_type(thread["path"], str, "thread path")
    side = optional_type(thread.get("diffSide"), str, "diffSide")
    line = optional_type(thread.get("line"), int, "line")
    if line is not None:
        return {
            "path": path,
            "startLine": optional_type(thread.get("startLine"), int, "startLine"),
            "line": line,
            "side": side,
            "basis": "current",
        }
    original_line = optional_type(thread.get("originalLine"), int, "originalLine")
    if original_line is not None:
        return {
            "path": path,
            "startLine": optional_type(
                thread.get("originalStartLine"), int, "originalStartLine"
            ),
            "line": original_line,
            "side": side,
            "basis": "original",
        }
    return {
        "path": path,
        "startLine": None,
        "line": None,
        "side": side,
        "basis": "unknown",
    }


def is_pending_review_comment(comment: JsonObject) -> bool:
    """True for a comment still attached to an unsubmitted (draft) review."""
    review = comment.get("pullRequestReview")
    return (
        review is not None
        and require_object(review, "pullRequestReview").get("state") == "PENDING"
    )


def _comment_author(comment: JsonObject) -> str | None:
    author = comment.get("author")
    if author is None:
        return None
    return optional_type(
        require_object(author, "author").get("login"), str, "comment author login"
    )


def flatten_comments(nodes: list[JsonObject]) -> list[_Comment]:
    return [
        {
            "id": require_type(comment["id"], str, "comment ID"),
            "author": _comment_author(comment),
            "body": require_type(comment.get("body", ""), str, "comment body"),
            "createdAt": optional_type(
                comment.get("createdAt"), str, "comment timestamp"
            ),
        }
        for comment in nodes
        if not is_pending_review_comment(comment)
    ]


def classify(thread: JsonObject, login: str) -> _ThreadState | None:
    connection = object_at(thread, "comments")
    nodes = require_objects(connection["nodes"], "review comment nodes")
    comments = flatten_comments(nodes)
    if not comments:
        return None
    truncated = require_type(
        object_at(connection, "pageInfo")["hasNextPage"], bool, "hasNextPage"
    )
    anchor = resolve_anchor(thread)
    first_hunk = next((hunk for node in nodes if (hunk := node.get("diffHunk"))), None)

    last_comment = comments[-1]
    record: _ThreadState = {
        "id": require_type(thread["id"], str, "thread ID"),
        "anchor": anchor,
        "isOutdated": require_type(thread["isOutdated"], bool, "thread outdating"),
        "commentCount": require_type(connection["totalCount"], int, "comment count"),
        "truncated": truncated,
        "lastAuthor": last_comment["author"],
        "lastCommentAt": last_comment["createdAt"],
        "state": "pending",
    }

    last_index = len(comments) - 1
    self_fix_bypass = last_comment["author"] == login and bool(
        FIX_KEYWORD_RE.search(last_comment["body"])
    )

    # A truncated thread cannot prove its last comment is ours, so treat it as unanswered.
    if last_comment["author"] == login and not truncated and not self_fix_bypass:
        record["state"] = "answered"
        return record

    # The fix!: note itself doesn't count as "my answer already given" — it's new work to surface.
    mine = [
        index
        for index, comment in enumerate(comments)
        if comment["author"] == login and not (self_fix_bypass and index == last_index)
    ]
    record["mode"] = "follow-up" if mine else "first-pass"
    record["diffHunk"] = optional_type(first_hunk, str, "diffHunk")
    record["comments"] = comments
    if mine:
        record["myLastReply"] = comments[mine[-1]]
        record["newComments"] = comments[mine[-1] + 1 :]
    return record


def build_state(pr_ref: str) -> tuple[DiscussionState, int]:
    owner, repo, number = parse_pr_ref(pr_ref)
    login = acting_login()
    meta = pr_metadata(owner, repo, number)

    pr_state = optional_type(meta.get("state"), str, "pull request state")
    state: DiscussionState = {
        "pr": {
            "owner": owner,
            "repo": repo,
            "number": number,
            "url": optional_type(meta.get("url"), str, "pull request URL"),
        },
        "actingLogin": login,
        "prState": pr_state,
        "isDraft": optional_type(
            meta.get("isDraft"), bool, "pull request draft status"
        ),
        "headRef": optional_type(meta.get("headRefName"), str, "head branch"),
        "baseRef": optional_type(meta.get("baseRefName"), str, "base branch"),
    }

    if pr_state != "OPEN":
        state["action"] = "stop"
        state["reason"] = f"PR state is {pr_state}, not OPEN"
        state["counts"] = {}
        state["threads"] = []
        return state, 1

    raw_threads = fetch_threads(owner, repo, number)
    resolved_count = 0
    live: list[_ThreadState] = []
    for thread in raw_threads:
        if require_type(thread["isResolved"], bool, "thread resolution"):
            resolved_count += 1
        elif (record := classify(thread, login)) is not None:
            live.append(record)

    answered = [t for t in live if t["state"] == "answered"]
    first_pass = [t for t in live if t.get("mode") == "first-pass"]
    follow_up = [t for t in live if t.get("mode") == "follow-up"]

    state["counts"] = {
        "total": len(raw_threads),
        "resolved": resolved_count,
        "answered": len(answered),
        "pendingFirstPass": len(first_pass),
        "pendingFollowUp": len(follow_up),
    }
    state["action"] = "skip" if not (first_pass or follow_up) else "proceed"
    state["threads"] = first_pass + follow_up
    state["answeredThreads"] = [
        {"id": t["id"], "path": t["anchor"]["path"], "lastAuthor": t["lastAuthor"]}
        for t in answered
    ]
    return state, 0


class _Args(argparse.Namespace):
    pr: str
    json_out: Path | None
    pretty: bool


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "pr", help="PR URL (https://github.com/owner/repo/pull/N) or owner/repo#N"
    )
    parser.add_argument(
        "--json-out", type=Path, help="also write the JSON state to this path"
    )
    parser.add_argument("--pretty", action="store_true", help="indent the JSON")
    args = parser.parse_args(namespace=_Args())

    try:
        state, exit_code = build_state(args.pr)
    except (GhError, ValueError, KeyError) as exception:
        print(json.dumps({"action": "stop", "reason": str(exception)}))
        return 1

    payload = json.dumps(state, indent=2 if args.pretty else None)
    print(payload)
    if args.json_out:
        args.json_out.write_text(payload + "\n", encoding="utf-8")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
