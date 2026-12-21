from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections.abc import Callable, Iterator, Sequence
from pathlib import Path
from typing import TypeGuard
from urllib.parse import unquote

from markdown_it import MarkdownIt
from markdown_it.token import Token

_FRONT_MATTER = re.compile(r"\A---\n.*?^---(?:\n|$)", re.MULTILINE | re.DOTALL)
_EXCLUDED = re.compile(r"(?:^|/)(?:_backup|_in-progress)(?:/|$)|(?:^|/)docs/kbs(?:/|$)")
_STYLE_EXCLUDED = re.compile(
    r"(?:^|/)fixtures(?:/|$)|^tests/wf/atlassian/regression/panel-alternatives\.md$"
)
_NONLOCAL = re.compile(r"^(?:[a-z][a-z\d+.-]*:|/|#)", re.IGNORECASE)
_PLACEHOLDER = re.compile(r"[<>{}$]")
_TABLE_PREFIX = re.compile(r"^[ \t]*(?:>[ \t]*)*")
_decode_json: Callable[[str], object] = json.loads


def _is_mapping(value: object) -> TypeGuard[dict[object, object]]:
    return isinstance(value, dict)


def _read_exceptions(path: Path) -> dict[str, set[str]]:
    if not path.exists():
        return {}

    raw = _decode_json(path.read_text(encoding="utf-8"))
    if not _is_mapping(raw):
        raise ValueError(f"{path}: expected an object keyed by source file")

    exceptions: dict[str, set[str]] = {}
    for source, links in raw.items():
        if not isinstance(source, str) or not _is_mapping(links):
            raise ValueError(f"{path}: expected link exceptions for {source!r}")
        allowed: set[str] = set()
        for target, reason in links.items():
            if (
                not isinstance(target, str)
                or not isinstance(reason, str)
                or not reason.strip()
            ):
                raise ValueError(
                    f"{path}: expected a destination and reason for {source}"
                )
            allowed.add(target)
        exceptions[source] = allowed
    return exceptions


def _tracked_markdown(root: Path) -> Iterator[Path]:
    result = subprocess.run(
        ["git", "ls-files", "--deduplicate", "-z"],
        cwd=root,
        stdout=subprocess.PIPE,
        check=True,
    )
    for entry in result.stdout.split(b"\0"):
        file = Path(os.fsdecode(entry))
        if file.suffix.lower() in {".md", ".markdown"} and not _EXCLUDED.search(
            file.as_posix()
        ):
            yield file


def _tokens(tokens: Sequence[Token]) -> Iterator[Token]:
    for token in tokens:
        yield token
        if token.children:
            yield from _tokens(token.children)


def _local_destination(target: str) -> str | None:
    if _NONLOCAL.match(target) or _PLACEHOLDER.search(unquote(target)):
        return None
    return unquote(target.split("#", 1)[0].split("?", 1)[0]) or None


def _violations(
    file: Path, root: Path, parser: MarkdownIt, allowed: set[str]
) -> Iterator[str]:
    absolute_file = root / file
    source = absolute_file.read_text(encoding="utf-8")
    body = _FRONT_MATTER.sub(lambda match: "\n" * match[0].count("\n"), source)
    lines = body.split("\n")
    missing: set[str] = set()
    for token in _tokens(parser.parse(body)):
        if (
            token.type == "table_open"
            and token.map
            and not _STYLE_EXCLUDED.search(file.as_posix())
        ):
            separator = token.map[0] + 1
            row = _TABLE_PREFIX.sub("", lines[separator]).rstrip(" \t")
            if " " in row or "\t" in row:
                yield f"{file}:{separator + 1}: use an unpadded table separator such as |---|---|"
        elif token.type in {"link_open", "image"}:
            target = token.attrGet("src" if token.type == "image" else "href")
            if not isinstance(target, str) or target in allowed or target in missing:
                continue
            destination = _local_destination(target)
            if destination and not (absolute_file.parent / destination).exists():
                missing.add(target)
                yield f"{file}: missing local link {target}"


def main() -> int:
    root = Path.cwd()
    parser = MarkdownIt("default")
    errors = 0
    try:
        exceptions = _read_exceptions(
            root / ".github/scripts/markdown-link-exceptions.json"
        )
        for file in _tracked_markdown(root):
            for violation in _violations(
                file, root, parser, exceptions.get(file.as_posix(), set())
            ):
                print(violation, file=sys.stderr)
                errors += 1
    except (OSError, ValueError, subprocess.CalledProcessError) as exception:
        print(f"Markdown check failed: {exception}", file=sys.stderr)
        return 1
    print(f"Markdown repository checks: {errors} error(s)")
    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
