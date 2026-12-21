"""Test double for GhCli — returns configured data without spawning subprocesses."""

from __future__ import annotations

from typing_extensions import override

from ...shared.json_fields import JsonObject
from ..gh_cli import GhCli


class FakeGhCli(GhCli):
    """In-memory GhCli substitute for use in tests.

    Usage::

        gh = FakeGhCli(
            pr_list_output="https://github.com/owner/repo/pull/1\\n",
            threads_raw=[{"id": "T1", "isResolved": False, ...}],
        )
        client = VCSClient(gh=gh)
    """

    def __init__(
        self,
        pr_list_output: list[JsonObject] | None = None,
        threads_raw: list[JsonObject] | None = None,
        issues_raw: list[JsonObject] | None = None,
        specs_raw: list[JsonObject] | None = None,
        checkout_error: Exception | None = None,
    ) -> None:
        self._pr_list_output = pr_list_output or []
        self._threads_raw = threads_raw or []
        self._issues_raw = issues_raw or []
        self._specs_raw = specs_raw or []
        self._checkout_error = checkout_error

    @override
    def pr_list(self, user: str, repo: str) -> list[JsonObject]:
        return self._pr_list_output

    @override
    def fetch_threads_raw(self, owner: str, repo: str, number: int) -> list[JsonObject]:
        return self._threads_raw

    @override
    def fetch_issues_raw(
        self, owner: str, repo: str, spec_number: int | None = None
    ) -> list[JsonObject]:
        return self._issues_raw

    @override
    def list_specs_raw(self, owner: str, repo: str) -> list[JsonObject]:
        return self._specs_raw

    @override
    def pr_checkout(self, pr_url: str) -> None:
        if self._checkout_error:
            raise self._checkout_error
