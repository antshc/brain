"""Merge a design sketch and its module map into one Markdown issue artifact body.

    bundle_artifacts.py --sketch PATH --out-dir DIR [--module-map FILE] [--max-chars N]

PATH is one sketch file or the sketch root directory; FILE is the module map that maps sketch files
to target repo paths, merged ahead of the sketch files. Every file becomes a `##` section holding its
content in a fenced block. Writes the single artifact body and `manifest.json` into DIR (absent or
empty); prints the manifest on stdout. Content-agnostic: never interprets file contents. Exit codes:
0 ok, 2 invalid input (binary file, oversized merge, non-empty DIR); errors go to stderr and nothing
is written.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ARTIFACT_NAME = "Design sketch"
DEFAULT_MAX_CHARS = 60000
METADATA_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
SKIPPED_DIRS = {".git", "__pycache__", "node_modules"}
MARKDOWN_SUFFIXES = {".md", ".markdown"}
LANGUAGES = {
    ".cs": "csharp", ".csx": "csharp", ".csproj": "xml", ".props": "xml", ".targets": "xml", ".xml": "xml",
    ".py": "python", ".ts": "typescript", ".tsx": "tsx", ".js": "javascript", ".jsx": "jsx", ".java": "java",
    ".kt": "kotlin", ".go": "go", ".rs": "rust", ".rb": "ruby", ".php": "php", ".swift": "swift", ".scala": "scala",
    ".c": "c", ".h": "c", ".cpp": "cpp", ".hpp": "cpp", ".sql": "sql", ".sh": "bash", ".ps1": "powershell",
    ".json": "json", ".jsonc": "jsonc", ".yaml": "yaml", ".yml": "yaml", ".toml": "toml", ".ini": "ini",
    ".tf": "hcl", ".hcl": "hcl", ".proto": "protobuf", ".graphql": "graphql", ".css": "css", ".scss": "scss",
    ".html": "html", ".htm": "html", ".mmd": "mermaid", ".diff": "diff", ".patch": "diff",
}


class BundleError(Exception):
    exit_code = 2


@dataclass(frozen=True)
class SketchFile:
    relative: str
    text: str
    suffix: str


def is_metadata(path: Path) -> bool:
    # `name:Zone.Identifier` and similar alternate-data-stream copies carry no sketch content.
    return ":" in path.name or path.name in METADATA_NAMES


def collect(sketch: Path) -> tuple[list[SketchFile], list[dict[str, str]]]:
    if not sketch.exists():
        raise BundleError(f"sketch path not found: {sketch}")
    root = sketch.parent if sketch.is_file() else sketch
    candidates = [sketch] if sketch.is_file() else sorted(
        (p for p in sketch.rglob("*") if p.is_file() and not SKIPPED_DIRS & set(p.relative_to(sketch).parts)),
        key=lambda p: p.relative_to(sketch).as_posix(),
    )
    files: list[SketchFile] = []
    skipped: list[dict[str, str]] = []
    errors: list[str] = []
    for path in candidates:
        relative = path.relative_to(root).as_posix()
        if is_metadata(path):
            skipped.append({"path": relative, "reason": "metadata"})
            continue
        data = path.read_bytes()
        if b"\x00" in data:
            errors.append(f"binary file cannot become a text artifact: {relative}")
            continue
        try:
            text = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            errors.append(f"file is not UTF-8 text: {relative}")
            continue
        if not text.strip():
            skipped.append({"path": relative, "reason": "empty"})
            continue
        files.append(SketchFile(relative, text, path.suffix.lower()))
    if errors:
        raise BundleError("; ".join(errors))
    if not files:
        raise BundleError(f"sketch has no text files: {sketch}")
    return files, skipped


def fence_for(text: str) -> str:
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    return "`" * max(3, longest + 1)


def render(files: list[SketchFile]) -> str:
    sections = []
    for file in files:
        fence = fence_for(file.text)
        language = "markdown" if file.suffix in MARKDOWN_SUFFIXES else LANGUAGES.get(file.suffix, "")
        sections.append(f"## `{file.relative}`\n\n{fence}{language}\n{file.text.rstrip()}\n{fence}\n")
    return "\n".join(["# Design sketch", "", *sections])


def bundle(
    sketch: Path, max_chars: int = DEFAULT_MAX_CHARS, module_map: Path | None = None,
) -> tuple[str, list[dict[str, str]]]:
    files, skipped = collect(sketch)
    if module_map is not None:
        if not module_map.is_file():
            raise BundleError(f"module map not found: {module_map}")
        map_files, map_skipped = collect(module_map)
        files = [*map_files, *files]
        skipped = [*map_skipped, *skipped]
    body = render(files)
    if len(body) > max_chars:
        raise BundleError(f"merged design sketch is {len(body)} characters, over the {max_chars} limit; raise --max-chars or trim the sketch")
    return body, skipped


def write(body: str, skipped: list[dict[str, str]], out_dir: Path) -> dict[str, object]:
    if out_dir.exists() and any(out_dir.iterdir()):
        raise BundleError(f"output directory is not empty: {out_dir}")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "001.md"
    path.write_text(body, encoding="utf-8")
    manifest: dict[str, object] = {
        "artifacts": [{"name": ARTIFACT_NAME, "type": "generic", "file": str(path.resolve())}], "skipped": skipped,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Merge design sketch files into one Markdown issue artifact body.")
    parser.add_argument("--sketch", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--module-map", type=Path)
    parser.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS)
    args = parser.parse_args(argv)
    try:
        body, skipped = bundle(args.sketch, args.max_chars, args.module_map)
        manifest = write(body, skipped, args.out_dir)
    except BundleError as exception:
        print(f"bundle_artifacts: {exception}", file=sys.stderr)
        return exception.exit_code
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
