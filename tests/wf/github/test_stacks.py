from __future__ import annotations

import json

from conftest import FakeGitHub

REPO = "acme/work"


def pull(number: int, head: str, base: str, state: str = "OPEN") -> dict:
    return {"number": number, "url": f"https://github.com/{REPO}/pull/{number}", "state": state, "isDraft": True,
            "baseRefName": base, "headRefName": head, "headRefOid": "a" * 40, "mergedAt": None}


def stack_fake(*pulls: dict, link: tuple[int, str, str] = (0, "", "")) -> FakeGitHub:
    fake = FakeGitHub(REPO)
    fake.stub(("gh", "stack", "--version"), (0, "gh stack version 0.3.0\n", ""))
    fake.stub(("gh", "stack", "link"), link)
    fake.stub(("gh", "repo", "view"), (0, json.dumps({"defaultBranchRef": {"name": "main"}}), ""))

    def view(argv: list[str]) -> tuple[int, str, str]:
        number = int(argv[argv.index("view") + 1])
        return 0, json.dumps(next(p for p in pulls if p["number"] == number)), ""

    def listing(argv: list[str]) -> tuple[int, str, str]:
        key = "headRefName" if "--head" in argv else "baseRefName"
        value = argv[argv.index("--head" if "--head" in argv else "--base") + 1]
        states = ("OPEN",) if argv[argv.index("--state") + 1] == "open" else ("OPEN", "MERGED", "CLOSED")
        return 0, json.dumps([p for p in pulls if p[key] == value and p["state"] in states]), ""

    fake.stub(("gh", "pr", "view"), view)
    fake.stub(("gh", "pr", "list"), listing)
    return fake


def test_stack_read_walks_from_a_middle_layer_to_trunk_and_top(run):
    fake = stack_fake(pull(1, "s-1", "main", "MERGED"), pull(2, "s-2", "s-1"), pull(3, "s-3", "s-2"))
    result = run("stack", "read", "--pr", f"{REPO}#2", gh=fake)
    assert result.code == 0
    assert [layer["number"] for layer in result.data["layers"]] == [1, 2, 3]
    assert result.data["trunk"] == "main" and result.data["current"] == 2


def test_stack_read_stops_at_trunk_even_when_a_pr_uses_trunk_as_head(run):
    fake = stack_fake(pull(9, "main", "release", "MERGED"), pull(1, "s-1", "main"))
    result = run("stack", "read", "--pr", f"{REPO}#1", gh=fake)
    assert [layer["number"] for layer in result.data["layers"]] == [1]


def test_stack_read_rejects_a_forked_stack(run):
    fake = stack_fake(pull(1, "s-1", "main"), pull(2, "s-2", "s-1"), pull(3, "s-3", "s-1"))
    result = run("stack", "read", "--pr", f"{REPO}#1", gh=fake)
    assert result.code == 2 and "not linear" in result.err


def test_stack_preflight_reports_missing_extension_with_install_hint(run):
    fake = FakeGitHub(REPO)
    fake.stub(("gh", "stack", "--version"), (1, "", 'unknown command "stack" for "gh"'))
    result = run("stack", "preflight", gh=fake)
    assert result.code == 1 and "gh extension install github/gh-stack" in result.err


def test_stack_link_runs_in_the_checkout_and_verifies_the_chain(run, repo):
    fake = stack_fake(pull(1, "s-1", "main"), pull(2, "s-2", "s-1"))
    fake.remote_url = f"https://github.com/{REPO}.git"
    result = run("stack", "link", "--repo", REPO, "--checkout", repo, "--base", "main", "--prs", "1", "2", gh=fake)
    assert result.code == 0 and result.data["linked"] is True
    argv, cwd = next(item for item in fake.cwds if item[0][:3] == ["gh", "stack", "link"])
    assert cwd == str(repo) and argv[-2:] == [f"https://github.com/{REPO}/pull/1", f"https://github.com/{REPO}/pull/2"]


def test_stack_link_failure_is_reported_while_the_base_chain_stays_authoritative(run, repo):
    fake = stack_fake(pull(1, "s-1", "main"), pull(2, "s-2", "s-1"), link=(1, "", "stacks not enabled"))
    fake.remote_url = f"https://github.com/{REPO}.git"
    result = run("stack", "link", "--repo", REPO, "--checkout", repo, "--base", "main", "--prs", "1", "2", gh=fake)
    assert result.code == 0 and result.data["linked"] is False and "not enabled" in result.data["linkError"]
    broken = stack_fake(pull(1, "s-1", "main"), pull(2, "s-2", "main"))
    broken.remote_url = fake.remote_url
    result = run("stack", "link", "--repo", REPO, "--checkout", repo, "--base", "main", "--prs", "1", "2", gh=broken)
    assert result.code == 3 and result.data["problems"]
