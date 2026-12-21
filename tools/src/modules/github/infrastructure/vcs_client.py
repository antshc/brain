"""Thin wrapper around the VCS host CLI (`gh`) for GraphQL and REST operations."""

from __future__ import annotations

import logging

from ..domain.comment import Comment
from ..domain.issue import Issue
from ..domain.issue_comment import IssueComment
from ..domain.pull_request import PullRequest
from ..domain.review_thread import ReviewThread
from ..shared.json_fields import (
    JsonObject,
    optional_type,
    require_array,
    require_object,
    require_objects,
    require_type,
)
from ..shared.pr_url import parse_pr_url
from .gh_cli import GhCli

logger = logging.getLogger(__name__)


class VCSClient:
    """Thin wrapper around the VCS host CLI for PR and review thread operations."""

    def __init__(self, *, gh: GhCli | None = None) -> None:
        self._gh = gh or GhCli()

    def list_prs(self, user: str, repo: str) -> list[PullRequest]:
        """Return open PRs authored by *user* in *repo* as PullRequest domain objects."""
        prs = self._gh.pr_list(user, repo)
        result: list[PullRequest] = []
        for pr in prs:
            url = require_type(pr["url"], str, "pull request URL")
            owner, repo_name, number = parse_pr_url(url)
            title = require_type(pr.get("title", ""), str, "pull request title")
            result.append(
                PullRequest(
                    owner=owner, repo=repo_name, number=number, url=url, title=title
                )
            )
        return result

    def checkout_pr(self, pr_url: str) -> None:
        """Check out a PR branch locally."""
        self._gh.pr_checkout(pr_url)

    def fetch_review_threads(
        self, owner: str, repo: str, number: int
    ) -> list[ReviewThread]:
        """Fetch review threads for a PR via GraphQL."""
        nodes = self._gh.fetch_threads_raw(owner, repo, number)
        return [self._thread_from_raw(node) for node in nodes]

    def fetch_issues(
        self, owner: str, repo: str, spec_number: int | None = None
    ) -> list[Issue]:
        """Fetch open issues via GraphQL — the open sub-issues of *spec_number* when given."""
        nodes = self._gh.fetch_issues_raw(owner, repo, spec_number)
        return [self._issue_from_raw(node) for node in nodes]

    def list_specs(self, owner: str, repo: str) -> list[Issue]:
        """Fetch open issues labelled `spec` via GraphQL."""
        nodes = self._gh.list_specs_raw(owner, repo)
        return [self._issue_from_raw(node) for node in nodes]

    def _thread_from_raw(self, raw: JsonObject) -> ReviewThread:
        """Map a raw GitHub API thread dict to a ReviewThread domain entity."""
        comments = [
            Comment(
                author=require_type(
                    require_object(comment["author"], "author")["login"],
                    str,
                    "author login",
                ),
                body=require_type(comment["body"], str, "comment body"),
            )
            for comment in require_objects(raw.get("comments", []), "review comments")
        ]
        start = optional_type(
            raw.get("startLine") or raw.get("line"), int, "thread start line"
        )
        end = optional_type(raw.get("line"), int, "thread end line")
        return ReviewThread(
            thread_id=require_type(raw["id"], str, "thread ID"),
            path=require_type(raw.get("path", ""), str, "thread path"),
            lines=f"{start}-{end}",
            is_resolved=require_type(
                raw.get("isResolved", False), bool, "thread resolution"
            ),
            comments=comments,
        )

    def _issue_from_raw(self, raw: JsonObject) -> Issue:
        """Map a raw GitHub API issue dict to an Issue domain entity."""
        labels = [
            require_type(
                label
                if isinstance(label, str)
                else require_object(label, "label")["name"],
                str,
                "label name",
            )
            for label in require_array(raw.get("labels", []), "issue labels")
        ]
        comments = [
            IssueComment(
                id=require_type(comment["id"], str, "issue comment ID"),
                body=require_type(comment.get("body", ""), str, "issue comment body"),
                created_at=require_type(
                    comment.get("createdAt", comment.get("created_at", "")),
                    str,
                    "issue comment date",
                ),
            )
            for comment in require_objects(raw.get("comments", []), "issue comments")
        ]
        return Issue(
            number=require_type(raw["number"], int, "issue number"),
            title=require_type(raw.get("title", ""), str, "issue title"),
            body=require_type(raw.get("body", ""), str, "issue body"),
            url=require_type(raw["url"], str, "issue URL"),
            labels=labels,
            comments=comments,
        )
