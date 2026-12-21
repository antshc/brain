#!/usr/bin/env python3
"""Fetch Issues use case: fetches actionable issues for a repository."""

from __future__ import annotations

from typing import TypedDict

from ...domain.issue import Issue
from ...domain.services.issue_filter import IssueFilter
from ...infrastructure.vcs_client import VCSClient


class _IssueCommentPayload(TypedDict):
    id: str
    body: str
    created_at: str


class IssuePayload(TypedDict):
    number: int
    title: str
    body: str
    url: str
    labels: list[str]
    comments: list[_IssueCommentPayload]


def fetch_issues(
    owner: str,
    repo: str,
    *,
    spec_number: int | None = None,
    vcs: VCSClient | None = None,
) -> list[IssuePayload]:
    """Fetch and return actionable issues for a repository as serialisable dicts."""
    vcs = vcs or VCSClient()
    issue_filter = IssueFilter()

    fetched_issues = vcs.fetch_issues(owner, repo, spec_number)
    actionable_issues = issue_filter.get_actionable_issues(fetched_issues)

    return [_issue_to_dict(issue) for issue in actionable_issues]


def _issue_to_dict(issue: Issue) -> IssuePayload:
    return {
        "number": issue.number,
        "title": issue.title,
        "body": issue.body,
        "url": issue.url,
        "labels": issue.labels,
        "comments": [
            {
                "id": comment.id,
                "body": comment.body,
                "created_at": comment.created_at,
            }
            for comment in issue.comments
        ],
    }
