from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

_TEMPLATE = (
    Path(__file__).resolve().parents[3]
    / "skills/engineering/kickstart-python/templates/check-markdown.py"
)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    subprocess.run(["git", "init", "--quiet", str(tmp_path)], check=True)
    return tmp_path


def _write(repo: Path, file: str, content: str) -> None:
    path = repo / file
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _check(repo: Path) -> subprocess.CompletedProcess[str]:
    subprocess.run(["git", "add", "."], cwd=repo, check=True)
    return subprocess.run(
        [sys.executable, str(_TEMPLATE)],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )


def test_checks_relative_links_including_references_and_images(repo: Path) -> None:
    _write(repo, "target file.md", "# Exists\n")
    _write(
        repo,
        ".github/guide.markdown",
        "[good](../target%20file.md#section) [bad](missing.md) "
        "![image](missing.png) [reference][ref] [duplicate](missing.md)\n\n"
        "[ref]: missing-ref.md\n",
    )

    result = _check(repo)

    assert result.returncode == 1
    assert result.stderr.splitlines() == [
        ".github/guide.markdown: missing local link missing.md",
        ".github/guide.markdown: missing local link missing.png",
        ".github/guide.markdown: missing local link missing-ref.md",
    ]


def test_ignores_non_repository_links_and_honors_exact_exceptions(repo: Path) -> None:
    _write(
        repo,
        "README.md",
        "---\ndescription: '[meta](missing.md)'\n---\n"
        "```markdown\n[code](missing.md)\n```\n\n"
        "`[inline](missing.md)` [anchor](#not-checked) [web](https://example.com) "
        "[runtime](/tmp/missing.md) [template]({{target}}) [generated](generated.md)\n",
    )
    _write(repo, "_backup/archived.md", "[archive](missing.md)\n")
    _write(
        repo,
        ".github/scripts/markdown-link-exceptions.json",
        json.dumps({"README.md": {"generated.md": "Created by the installer"}}),
    )

    result = _check(repo)
    assert result.returncode == 0, result.stderr

    _write(repo, "other.md", "[this exception does not apply here](generated.md)\n")
    result = _check(repo)
    assert result.returncode == 1
    assert result.stderr.splitlines() == ["other.md: missing local link generated.md"]


def test_reports_padded_table_separators_without_flagging_cells_or_code(
    repo: Path,
) -> None:
    _write(
        repo,
        "README.md",
        "| A | B |\n|---|:---:|\n| a | b |\n\n"
        "```markdown\n| A | B |\n| --- | --- |\n```\n\n"
        "> | A | B |\n> | --- | :---: |\n",
    )

    result = _check(repo)

    assert result.returncode == 1
    assert result.stderr.splitlines() == [
        "README.md:11: use an unpadded table separator such as |---|---|",
    ]
