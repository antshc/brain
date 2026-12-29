"""Cache a fetched page's attachments to disk and resolve its diagram/attachment placeholders
(I/O: Confluence REST via `atlassian-python-api`).

`/map-markdown-adf`'s `adf-to-md` turns every Draw.io macro into a `<!-- adf:diagram
drawio="<name>" -->` placeholder, and every `media`/`mediaSingle`/`mediaGroup` node into a
neutral `<!-- adf:attachment media-id="<id>" alt="<alt>" -->` placeholder (see references/map-markdown-adf.md's
mapping table). This module classifies and resolves each one:
1. A `{name}.source.mmd` sidecar exists (a `/publish-page`-rendered diagram, drawio-macro or
   media-based) -> inline the verbatim ```mermaid fence (see publish-page's "Round-trip
   sidecar" section).
2. No sidecar, the file looks like an image -> a Markdown image reference.
3. No sidecar, not an image -> a plain Markdown link.
Rules 2 and 3 point at the copy `fetch_attachment_snapshot`/`publish_attachment_cache` cached
under the page's `.md.assets/` directory.

Attachment metadata and bytes are fetched exactly once per assembly, via
`fetch_attachment_snapshot`, and reused by both cache publication and placeholder resolution.
Cache publication is atomic (`publish_attachment_cache`): every download and disk write happens
into a staging directory first, and only a fully-written staging directory ever replaces the
live cache, so a failed refresh never leaves a partial cache and never damages a prior complete
one. Every failure mode raises `AttachmentRetrievalError` carrying only a safe exception
category (its class name) — never the original exception text, which may hold a signed media
URL or an auth token; callers degrade to a one-line note instead of failing the whole fetch.
"""
from __future__ import annotations

import re
import shutil
from dataclasses import dataclass, field
from hashlib import sha256
from pathlib import Path
from typing import Any
from urllib.parse import quote
from uuid import uuid4

from requests.exceptions import RequestException

from ..confluence_client import error_label

_DRAWIO_PLACEHOLDER_RE = re.compile(r'<!-- adf:diagram drawio="([^"]*)" -->')
_ATTACHMENT_PLACEHOLDER_RE = re.compile(
    r'<!-- adf:attachment media-id="([^"]*)" alt="([^"]*)"(?: width="(\d+)" height="(\d+)")?'
    r'(?: display-width="([^"]*)")?(?: layout="([^"]*)")? -->'
)

_ANY_PLACEHOLDER_RE = re.compile(r"<!-- adf:(diagram|attachment) ")

_IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".bmp")


class AttachmentRetrievalError(Exception):
    """Listing, downloading, or cache-publishing page attachments failed. The message is always
    a short, safe category (an exception class name, or a fixed reason string) — never the
    original exception text, which may carry a signed media URL, a query token, or other
    credential-like material.
    """


@dataclass(frozen=True)
class AttachmentSnapshot:
    """Referenced attachments plus the number of metadata rows inspected."""

    attachments: list[dict]
    downloaded: dict[str, bytes]
    listed_count: int = 0
    failures: dict[str, str] = field(default_factory=dict)
    page_id: str | None = field(default=None, compare=False)


def media_size_comment(
    width: str | None,
    height: str | None,
    display_width: str | None,
    layout: str | None,
    media_id: str | None = None,
    content_sha256: str | None = None,
    page_id: str | None = None,
) -> str:
    """`<!-- media-size: ... -->` carrying every size/position fact the placeholder had, or "".
    `publish-page` reads it back so a republished image keeps its size and layout."""
    parts = []
    if width and height:
        parts += [f"width={width}", f"height={height}"]
    if display_width:
        parts.append(f"display-width={display_width}")
    if layout:
        parts.append(f"layout={layout}")
    if media_id:
        parts.append(f"media-id={media_id}")
    if content_sha256:
        parts.append(f"sha256={content_sha256}")
    if page_id:
        parts.append(f"page-id={page_id}")
    return f"<!-- media-size: {' '.join(parts)} -->" if parts else ""


def _looks_like_image(name: str) -> bool:
    return name.lower().endswith(_IMAGE_EXTENSIONS)


def has_diagram_placeholder(markdown: str) -> bool:
    return bool(_ANY_PLACEHOLDER_RE.search(markdown))


def find_attachment_reference_nodes(node: object) -> list[dict]:
    """Recursively scan a raw ADF (sub)tree for nodes that reference an attached file: a
    generic-file `media` node, an image `media` node (its `alt` names an image file), or a
    Draw.io `extension` macro. Pure/offline, no REST — used only to decide whether it's worth
    touching Confluence attachments at all.
    """
    found: list[dict] = []
    if isinstance(node, dict):
        node_type = node.get("type")
        attrs = node.get("attrs") or {}
        if node_type == "media":
            if attrs.get("type") == "file" or _looks_like_image(attrs.get("alt", "")):
                found.append(node)
        elif node_type == "extension" and "drawio" in attrs.get("extensionKey", ""):
            found.append(node)
        for value in node.values():
            found.extend(find_attachment_reference_nodes(value))
    elif isinstance(node, list):
        for item in node:
            found.extend(find_attachment_reference_nodes(item))
    return found


def has_attachment_reference(body: dict) -> bool:
    return bool(find_attachment_reference_nodes(body))


def _sidecar_title(diagram_filename: str) -> str:
    """`{name}.drawio` / `{name}.png` -> `{name}.source.mmd`."""
    stem = diagram_filename.rsplit(".", 1)[0]
    return f"{stem}.source.mmd"


def list_attachments(confluence: Any, page_id: str) -> list[dict]:
    try:
        response = confluence.get(
            f"/rest/api/content/{page_id}/child/attachment",
            params={"limit": 200, "expand": "extensions.fileId"},
        )
    except RequestException as exception:
        status = getattr(getattr(exception, "response", None), "status_code", None)
        if status != 410:
            raise
        response = confluence.get(
            f"/api/v2/pages/{page_id}/attachments",
            params={"limit": 200},
        )
    return response.get("results", [])


def _attachment_file_id(attachment: dict) -> str | None:
    file_id = attachment.get("fileId")
    extensions = attachment.get("extensions")
    if not isinstance(file_id, str) and isinstance(extensions, dict):
        file_id = extensions.get("fileId")
    return file_id if isinstance(file_id, str) and file_id else None


def _find_by_file_id(attachments: list[dict], file_id: str) -> dict | None:
    return next((a for a in attachments if _attachment_file_id(a) == file_id), None)


def download_attachment_bytes(confluence: Any, attachment: dict) -> bytes:
    """Always bytes, so binary attachments (`.png`, `.drawio`) aren't corrupted by a text decode."""
    try:
        content = confluence.get(attachment["_links"]["download"], not_json_response=True)
    except RequestException as exception:
        status = getattr(getattr(exception, "response", None), "status_code", None)
        attachment_id = attachment.get("id")
        if status != 410 or not isinstance(attachment_id, str) or not attachment_id:
            raise
        content = confluence.get(
            f"/rest/api/content/{attachment_id}/download",
            not_json_response=True,
        )
    return content if isinstance(content, bytes) else content.encode("utf-8")


def referenced_attachment_titles(attachments: list[dict], body: object) -> set[str]:
    """Attachment titles needed to resolve every file/media and Mermaid source in `body`."""
    file_ids: set[str] = set()
    diagram_sidecars: set[str] = set()
    for node in find_attachment_reference_nodes(body):
        attrs = node.get("attrs", {})
        if node.get("type") == "media":
            file_id = attrs.get("id")
            if isinstance(file_id, str) and file_id:
                file_ids.add(file_id)
            continue
        params = attrs.get("parameters", {})
        name = (
            params.get("guestParams", {}).get("diagramName", "")
            or params.get("macroParams", {}).get("diagramName", {}).get("value", "")
        )
        if isinstance(name, str) and name:
            diagram_sidecars.add(_sidecar_title(name))

    titles = set(diagram_sidecars)
    for attachment in attachments:
        if _attachment_file_id(attachment) in file_ids:
            title = attachment["title"]
            titles.add(title)
            titles.add(_sidecar_title(title))
    return titles


def fetch_attachment_snapshot(
    confluence: Any,
    page_id: str,
    body: object | None = None,
) -> AttachmentSnapshot:
    """List attachments once, then download only files referenced by `body`. Passing no `body`
    retains the historical all-attachment behavior for direct callers.
    """
    try:
        attachments = list_attachments(confluence, page_id)
        titles = referenced_attachment_titles(attachments, body) if body is not None else {
            attachment["title"] for attachment in attachments
        }
        referenced = [attachment for attachment in attachments if attachment["title"] in titles]
        downloaded: dict[str, bytes] = {}
        failures: dict[str, str] = {}
        for attachment in referenced:
            title = attachment["title"]
            try:
                downloaded[title] = download_attachment_bytes(confluence, attachment)
            except RequestException as exception:
                failures[title] = error_label(exception)
    except RequestException as exception:
        raise AttachmentRetrievalError(error_label(exception)) from None
    if failures and body is None:
        raise AttachmentRetrievalError(next(iter(failures.values())))
    return AttachmentSnapshot(
        attachments=referenced,
        downloaded=downloaded,
        listed_count=len(attachments),
        failures=failures,
        page_id=page_id,
    )


def _publish_staged_directory(staging_path: Path, target_path: Path) -> None:
    """Atomically swap `staging_path` in as `target_path`. A prior `target_path` is renamed aside
    first and only removed once the swap succeeds; any failure restores it.
    """
    backup_path: Path | None = None
    if target_path.exists():
        backup_path = target_path.parent / f"{target_path.name}.bak-{uuid4().hex}"
        target_path.rename(backup_path)
    try:
        staging_path.rename(target_path)
    except OSError:
        if backup_path is not None:
            backup_path.rename(target_path)
        raise
    else:
        if backup_path is not None:
            shutil.rmtree(backup_path, ignore_errors=True)


def publish_attachment_cache(snapshot: AttachmentSnapshot, assets_dir: str) -> None:
    """Write every already-downloaded attachment into a sibling staging directory, then publish
    it in place of `assets_dir` only once every file is written. On any failure the staging
    directory is removed and `assets_dir` (a prior complete cache, if any) is left untouched.
    """
    if not snapshot.attachments or not snapshot.downloaded:
        return
    assets_path = Path(assets_dir)
    staging_path = assets_path.parent / f"{assets_path.name}.staging-{uuid4().hex}"
    try:
        if snapshot.failures and assets_path.is_dir():
            shutil.copytree(assets_path, staging_path)
        else:
            staging_path.mkdir(parents=True, exist_ok=True)
        for title, content in snapshot.downloaded.items():
            (staging_path / title).write_bytes(content)
        _publish_staged_directory(staging_path, assets_path)
    except OSError as exception:
        shutil.rmtree(staging_path, ignore_errors=True)
        raise AttachmentRetrievalError(type(exception).__name__) from None


def _relative_link(assets_dir_name: str, filename: str) -> str:
    """Percent-encoded path relative to the Markdown file's own directory, e.g.
    `page.md.assets/Screenshot%202026-02-10%20113535.png`."""
    return f"{assets_dir_name}/{quote(filename)}"


def _missing_sidecar_note(sidecar_title: str) -> str:
    return (
        f'<!-- adf:diagram source unavailable: "{sidecar_title}" not attached to this page; '
        "republish with /publish-page to enable round-trip -->"
    )


def _fence(source: str) -> str:
    return f"```mermaid\n{source.rstrip(chr(10))}\n```"


def _kind_for_name(name: str) -> str:
    return "image" if _looks_like_image(name) else "file"


def _unavailable_note(kind: str, reason: str) -> str:
    return f"<!-- adf:{kind} source unavailable: {reason} -->"


def _failure_note(kind: str, category: str) -> str:
    return _unavailable_note(kind, f"attachment retrieval failed ({category})")


def restore_diagrams(markdown: str, snapshot: AttachmentSnapshot, assets_dir_name: str) -> str:
    """Substitute every `<!-- adf:diagram ... -->` / `<!-- adf:attachment ... -->` placeholder:
    a mermaid fence when a `{name}.source.mmd` sidecar exists, else a Markdown image or a plain
    link into `assets_dir_name`. Resolves entirely from `snapshot` — no REST call of its own.
    """
    if not has_diagram_placeholder(markdown):
        return markdown

    attachments = snapshot.attachments
    downloaded = snapshot.downloaded

    def _sidecar_text(sidecar_title: str) -> str | None:
        content = downloaded.get(sidecar_title)
        if content is None:
            return None
        return content.decode("utf-8") if isinstance(content, bytes) else content

    def _replace_drawio(match: re.Match) -> str:
        sidecar_title = _sidecar_title(match.group(1))
        text = _sidecar_text(sidecar_title)
        if text is None:
            return _missing_sidecar_note(sidecar_title)
        return _fence(text)

    def _replace_attachment(match: re.Match) -> str:
        media_id, alt = match.group(1), match.group(2)
        attachment = _find_by_file_id(attachments, media_id)
        if attachment is None:
            kind = _kind_for_name(alt)
            return _unavailable_note(kind, f'attachment for media-id="{media_id}" not found')
        filename = attachment["title"]
        kind = _kind_for_name(filename or alt)
        sidecar_title = _sidecar_title(filename)
        text = _sidecar_text(sidecar_title)
        if text is not None:
            return _fence(text)
        if filename not in downloaded:
            category = snapshot.failures.get(filename, "download unavailable")
            return _failure_note(kind, category)
        content = downloaded[filename]
        if kind == "image":
            metadata = media_size_comment(
                *match.group(3, 4, 5, 6),
                media_id=media_id,
                content_sha256=sha256(content).hexdigest(),
                page_id=snapshot.page_id,
            )
        else:
            metadata = media_size_comment(
                None,
                None,
                None,
                None,
                media_id=media_id,
                content_sha256=sha256(content).hexdigest(),
                page_id=snapshot.page_id,
            )
        link = _relative_link(assets_dir_name, filename)
        if _looks_like_image(filename) or _looks_like_image(alt):
            image_line = f"![{alt or filename}]({link})"
            return f"{image_line}\n{metadata}" if metadata else image_line
        return f"[{filename}]({link})\n{metadata}" if metadata else f"[{filename}]({link})"

    markdown = _DRAWIO_PLACEHOLDER_RE.sub(_replace_drawio, markdown)
    markdown = _ATTACHMENT_PLACEHOLDER_RE.sub(_replace_attachment, markdown)
    return markdown


def restore_diagrams_skipped(markdown: str) -> str:
    """`--attachments skip`: retrieval was never attempted, so every placeholder says so."""
    markdown = _DRAWIO_PLACEHOLDER_RE.sub(
        _unavailable_note("diagram", "attachment retrieval skipped (--attachments skip)"),
        markdown,
    )
    return _ATTACHMENT_PLACEHOLDER_RE.sub(
        lambda match: _unavailable_note(
            _kind_for_name(match.group(2)),
            "attachment retrieval skipped (--attachments skip)",
        ),
        markdown,
    )


def restore_diagrams_failed(markdown: str, category: str) -> str:
    """`--attachments auto` after a failed retrieval: every placeholder names the safe category."""
    markdown = _DRAWIO_PLACEHOLDER_RE.sub(_failure_note("diagram", category), markdown)
    return _ATTACHMENT_PLACEHOLDER_RE.sub(
        lambda match: _failure_note(_kind_for_name(match.group(2)), category),
        markdown,
    )
