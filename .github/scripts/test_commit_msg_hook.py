from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest


HOOKS = Path(__file__).resolve().parents[2] / ".githooks"
FORBIDDEN = "someone@" + "HPE.com"
ALLOWED = "someone@example.com"


def commit(
    repo: Path, *, author: str = ALLOWED, committer: str = ALLOWED, message: str = "test", content: str = "ok"
) -> subprocess.CompletedProcess[str]:
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env |= {
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "a",
        "GIT_AUTHOR_EMAIL": author,
        "GIT_COMMITTER_NAME": "c",
        "GIT_COMMITTER_EMAIL": committer,
    }

    def git(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(["git", *args], cwd=repo, env=env, capture_output=True, text=True, check=False)

    git("init", "-q").check_returncode()
    (repo / "file.txt").write_text(content)
    git("add", "file.txt").check_returncode()
    # Isolate commit-msg from the repository's pre-commit hook.
    hooks = repo / ".git" / "test-hooks"
    hooks.mkdir()
    (hooks / "commit-msg").symlink_to(HOOKS / "commit-msg")
    return git("-c", f"core.hooksPath={hooks}", "commit", "-q", "-m", message)


def test_allows_clean_commit(tmp_path: Path) -> None:
    result = commit(tmp_path)

    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize(
    ("kwargs", "location"),
    [
        ({"author": FORBIDDEN}, "author"),
        ({"committer": FORBIDDEN}, "committer"),
        ({"message": f"test\n\nCo-authored-by: x <{FORBIDDEN}>"}, "commit message"),
        ({"content": f"mail {FORBIDDEN}"}, "staged files"),
    ],
)
def test_blocks_forbidden_address(tmp_path: Path, kwargs: dict[str, str], location: str) -> None:
    result = commit(tmp_path, **kwargs)

    assert result.returncode != 0
    assert f"HPE email address in {location}" in result.stderr
