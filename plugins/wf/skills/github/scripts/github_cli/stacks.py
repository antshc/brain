"""Stacked pull requests: `gh stack` preflight, native stack linking, and base-chain reads."""
from __future__ import annotations

import argparse
import re
from typing import Any

from .gh import Gh, GhError, UsageError, parse_ref, repository
from .pr_git import checkout, verify_remote

FIELDS = "number,url,state,isDraft,baseRefName,headRefName,headRefOid,mergedAt"
INSTALL_HINT = "install it with `gh extension install github/gh-stack`"


def stack_version(gh: Gh) -> str:
    code, out, err = gh.raw("stack", "--version")
    match = re.search(r"\d+\.\d+\.\d+", out)
    if code or not match:
        raise GhError(f"gh stack extension unavailable; {INSTALL_HINT}: {(err or out).strip()}")
    return match.group(0)


def stack_preflight(gh: Gh, args: argparse.Namespace) -> dict[str, Any]:
    return {"extension": "github/gh-stack", "version": stack_version(gh)}


def _pulls(gh: Gh, repo: str, *filters: str) -> list[dict[str, Any]]:
    found = gh.json("pr", "list", "--repo", repo, *filters, "--json", FIELDS)
    if not isinstance(found, list):
        raise GhError("incomplete pull request list")
    return found


def _below(gh: Gh, repo: str, pr: dict[str, Any]) -> dict[str, Any] | None:
    """The layer whose head branch this PR targets; none means the base is the trunk."""
    found = _pulls(gh, repo, "--head", pr["baseRefName"], "--state", "all")
    live = [item for item in found if item["state"] in ("OPEN", "MERGED")]
    if len(live) > 1:
        raise UsageError(f"{len(live)} PRs use head {pr['baseRefName']}; resolve the stack manually")
    return live[0] if live else None


def _above(gh: Gh, repo: str, pr: dict[str, Any]) -> dict[str, Any] | None:
    found = _pulls(gh, repo, "--base", pr["headRefName"], "--state", "open")
    if len(found) > 1:
        raise UsageError(f"{len(found)} open PRs target {pr['headRefName']}; the stack is not linear")
    return found[0] if found else None


def default_branch(gh: Gh, repo: str) -> str:
    return gh.json("repo", "view", repo, "--json", "defaultBranchRef")["defaultBranchRef"]["name"]


def read_chain(gh: Gh, repo: str, number: int, trunk: str | None = None) -> dict[str, Any]:
    """Walk base/head links from one PR to the trunk and to the open top; `trunk` defaults to the repo default."""
    trunk = trunk or default_branch(gh, repo)
    start = gh.json("pr", "view", str(number), "--repo", repo, "--json", FIELDS)
    chain, seen = [start], {start["number"]}
    while chain[0]["baseRefName"] != trunk and (below := _below(gh, repo, chain[0])) is not None:
        if below["number"] in seen:
            raise UsageError(f"stack cycle at PR #{below['number']}")
        chain.insert(0, below)
        seen.add(below["number"])
    while (above := _above(gh, repo, chain[-1])) is not None:
        if above["number"] in seen:
            raise UsageError(f"stack cycle at PR #{above['number']}")
        chain.append(above)
        seen.add(above["number"])
    if chain[0]["baseRefName"] != trunk:
        raise UsageError(f"stack bottom PR #{chain[0]['number']} targets {chain[0]['baseRefName']}, not {trunk}")
    current = next((pr for pr in chain if pr["state"] == "OPEN"), None)
    return {"repository": repo, "trunk": trunk, "layers": chain,
            "current": current["number"] if current else None}


def stack_read(gh: Gh, args: argparse.Namespace) -> dict[str, Any]:
    ref = parse_ref(args.pr, kind="pull")
    return read_chain(gh, ref.repo, ref.number, args.trunk)


def stack_link(gh: Gh, args: argparse.Namespace) -> dict[str, Any]:
    repo = repository(args.repo)
    root = checkout(gh, args)
    verify_remote(gh, root, args.remote, repo)
    numbers = [parse_ref(value, repo, kind="pull").number for value in args.prs]
    if len(set(numbers)) != len(numbers) or not numbers:
        raise UsageError("expected distinct stack PRs, bottom first")
    stack_version(gh)
    urls = [f"https://github.com/{repo}/pull/{number}" for number in numbers]
    code, out, err = gh.raw_in(root, "stack", "link", "--base", args.base, "--remote", args.remote, *urls)
    chain = read_chain(gh, repo, numbers[-1], args.base)
    observed = [pr["number"] for pr in chain["layers"]]
    problems = []
    if observed[-len(numbers):] != numbers:
        problems.append(f"base chain {observed} differs from expected {numbers} on {args.base}")
    result = {"linked": code == 0, "chain": chain, "problems": problems}
    if code:
        result["linkError"] = (err or out).strip()
    return result


def register(command: Any) -> None:
    command("stack", "preflight", stack_preflight)
    p = command("stack", "read", stack_read)
    p.add_argument("--pr", required=True)
    p.add_argument("--trunk")
    p = command("stack", "link", stack_link)
    for flag in ("repo", "checkout", "base"):
        p.add_argument(f"--{flag}", required=True)
    p.add_argument("--remote", default="origin")
    p.add_argument("--prs", action="extend", nargs="+", required=True)
