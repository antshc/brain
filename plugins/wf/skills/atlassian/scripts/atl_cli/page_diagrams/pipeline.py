"""Full publish pipeline: extract -> md-to-adf -> create/attach -> substitute -> publish,
run end to end by `run` (see cli.py). Markdown->ADF runs in-process through `map_markdown`.
"""
from __future__ import annotations

import copy
import json
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

from atlassian.errors import ApiError
from requests.exceptions import RequestException

from ..confluence_client import error_category, get_confluence
from ..conversion_guard import guard_adf, lint_markdown, validate_markdown
from ..map_markdown import ConversionError, md_to_adf
from . import comment_guard, renderers
from .adf import (
    attachment_node,
    drawio_node,
    media_node,
    substitute_drawio,
    substitute_markers,
)
from .attachments import upload_diagrams, upload_files
from .custom_content import upsert_diagram
from .env import (
    load_credentials,
    load_drawio_extension_key,
    load_renderer,
    load_swimlane_drawio_enabled,
    site_url,
)
from .local_media import extract_local_media
from .mermaid import extract_mermaid, render_diagrams
from .patterns import HEADING_RE, strip_ignored_sections
from .rest_publish import (
    adf_body_size,
    create_page_adf,
    get_page_snapshot,
    get_page_version,
    update_page_adf,
    verify_page_parent,
)
from .table_widths import has_tables, preserve_table_widths


class CreatedPageError(RuntimeError):
    """A create run made the placeholder page, then a later step failed; carries the new id so
    the caller resumes with `--page-id` instead of creating a duplicate."""

    def __init__(self, page_id: str, cause: BaseException) -> None:
        self.page_id = page_id
        self.cause = cause
        super().__init__(f"page {page_id} was created but publish did not finish ({_cause_label(cause)}); re-run with --page-id {page_id}")


def _cause_label(cause: BaseException) -> str:
    if isinstance(cause, (RuntimeError, ValueError, KeyError)):
        return f"{type(cause).__name__}: {cause}"
    status = getattr(getattr(cause, "response", None), "status_code", None)
    return f"{type(cause).__name__} {status}" if status is not None else type(cause).__name__


def resolve_title(md_text: str, explicit: str | None) -> str:
    """Explicit title wins; else the first '#' heading; else a ValueError naming --title."""
    if explicit:
        return explicit
    match = HEADING_RE.search(md_text)
    if match:
        return match.group(2).strip()
    raise ValueError("no title resolved: pass --title or add a '#' heading to the Markdown")


def strip_title_heading(adf: dict) -> dict:
    """Drop a leading level-1 heading: Confluence renders the page title itself, so keeping
    it would show the title twice. `fetch-page` re-adds it as `# <title>` on the way back."""
    content = adf.get("content", [])
    if content and content[0].get("type") == "heading" and content[0].get("attrs", {}).get("level") == 1:
        content = content[1:] or [{"type": "paragraph", "content": []}]
        return {**adf, "content": content}
    return adf


def convert_markdown_to_adf(
    processed_md: str,
    *,
    table_metadata: dict[int, frozenset[str]] | None = None,
    width_warnings: list[str] | None = None,
) -> dict:
    try:
        doc = md_to_adf(processed_md, table_metadata=table_metadata, width_warnings=width_warnings)
        guard_adf(doc)
        return doc
    except ConversionError as exception:
        raise RuntimeError(f"map-markdown-adf md-to-adf failed: error: {exception}") from None


def _diagram_note_node(name: str) -> dict:
    return {
        "type": "paragraph",
        "content": [
            {
                "type": "text",
                "text": f"[Diagram '{name}' upload pending]",
            }
        ],
    }


def substitute_diagram_notes(
    adf: dict, diagrams: list[dict], local_media: list[dict] | None = None
) -> tuple[dict, int]:
    """Replace every marker paragraph with a placeholder note until its upload lands."""
    names_by_index = {str(d["index"]): d["name"] for d in diagrams}
    if local_media:
        names_by_index.update({str(m["index"]): m["filename"] for m in local_media})
    return substitute_markers(adf, lambda index: _diagram_note_node(names_by_index[index]))


def _upload_state_path(assets_dir: str) -> Path:
    return Path(assets_dir) / "upload-state.json"


def _read_upload_state(assets_dir: str) -> dict:
    path = _upload_state_path(assets_dir)
    if not path.is_file():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return payload if isinstance(payload, dict) else {}


def _reuse_unchanged_local_media(
    local_media: list[dict],
    upload_state: dict,
    page_id: str,
) -> tuple[dict[str, str], list[dict]]:
    reused: dict[str, str] = {}
    upload: list[dict] = []
    state_files = (
        upload_state.get("files", {})
        if str(upload_state.get("pageId")) == page_id
        else {}
    )
    for media in local_media:
        media_id = media.get("media_id")
        expected_hash = media.get("sha256")
        actual_hash = sha256(Path(media["path"]).read_bytes()).hexdigest()
        source_page_id = media.get("page_id")
        state = state_files.get(media["filename"])
        state_file_id = state.get("fileId") if isinstance(state, dict) else None
        state_hash = state.get("sha256") if isinstance(state, dict) else None
        if (
            isinstance(media_id, str)
            and source_page_id == page_id
            and expected_hash == actual_hash
        ):
            reused[media["filename"]] = media_id
        elif isinstance(state_file_id, str) and state_hash == actual_hash:
            reused[media["filename"]] = state_file_id
        else:
            upload.append(media)
    return reused, upload


def _write_upload_state(
    assets_dir: str,
    page_id: str,
    local_media: list[dict],
    file_ids: dict[str, str],
) -> None:
    files = {
        media["filename"]: {
            "fileId": file_ids[media["filename"]],
            "sha256": sha256(Path(media["path"]).read_bytes()).hexdigest(),
        }
        for media in local_media
        if media["filename"] in file_ids
    }
    state = {"pageId": page_id, "files": files}
    path = _upload_state_path(assets_dir)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def _drawio_nodes_by_index(
    confluence, page_id: str, diagrams: list[dict], extension_key: str, base_url: str
) -> dict[str, dict]:
    """Register each rendered diagram as custom content and build its macro node.

    Runs after the attachments are uploaded — the macro points at a `.drawio` file that has
    to already be on the page for the app to have anything to open. Skips diagrams Draw.io
    could not import: those fell back to a PNG and have no custom content to register.
    """
    nodes: dict[str, dict] = {}
    for d in diagrams:
        if d["renderer"] != renderers.DRAWIO:
            continue
        content = upsert_diagram(confluence, page_id, d["diagram_name"], d["search"])
        nodes[str(d["index"])] = drawio_node(
            extension_key=extension_key,
            page_id=page_id,
            cust_content_id=content["id"],
            diagram_name=d["diagram_name"],
            width=d["width"],
            height=d["height"],
            base_url=base_url,
            revision=content["revision"],
        )
    return nodes


def _publish_with_diagrams(
    base_adf: dict,
    diagrams: list[dict],
    local_media: list[dict],
    credentials: dict[str, str],
    page_id: str | None,
    space_id: str | None,
    title: str,
    assets_dir: str,
    mermaid_bg: str,
    renderer: str,
    drawio_extension_key: str | None,
    swimlane_drawio_enabled: bool,
    parent_id: str | None = None,
    snapshot_version: int | None = None,
) -> tuple[dict, dict]:
    confluence = get_confluence(credentials)

    if page_id:
        target_page_id = page_id
    else:
        placeholder_adf = copy.deepcopy(base_adf)
        substitute_diagram_notes(placeholder_adf, diagrams, local_media)
        created = create_page_adf(
            confluence, space_id, title, placeholder_adf,
            **({"parent_id": parent_id} if parent_id is not None else {}),
        )
        target_page_id = created["id"]

    try:
        if parent_id is not None:
            verify_page_parent(confluence, target_page_id, parent_id)
        if diagrams:
            render_diagrams(
                diagrams,
                assets_dir,
                background=mermaid_bg,
                renderer=renderer,
                swimlane_drawio_enabled=swimlane_drawio_enabled,
            )
        filename_to_file_id = upload_diagrams(confluence, target_page_id, diagrams)
        reused_file_ids, media_to_upload = _reuse_unchanged_local_media(
            local_media,
            _read_upload_state(assets_dir),
            target_page_id,
        )
        uploaded_file_ids = upload_files(
            confluence,
            target_page_id,
            [{"path": m["path"], "filename": m["filename"]} for m in media_to_upload],
        )
        filename_to_file_id.update(reused_file_ids)
        filename_to_file_id.update(uploaded_file_ids)
        _write_upload_state(assets_dir, target_page_id, local_media, filename_to_file_id)

        local_media_nodes = {
            str(m["index"]): (
                media_node(
                    filename_to_file_id[m["filename"]],
                    target_page_id,
                    alt=m["filename"],
                    width_height=(m["width"], m["height"]) if "width" in m else None,
                    display_width=m.get("display_width"),
                    layout=m.get("layout"),
                )
                if m["is_image"]
                else attachment_node(filename_to_file_id[m["filename"]], target_page_id)
            )
            for m in local_media
        }

        if renderer == renderers.DRAWIO:
            nodes_by_index = _drawio_nodes_by_index(
                confluence, target_page_id, diagrams, drawio_extension_key, f"{site_url(credentials)}/wiki"
            )
            for d in diagrams:
                if d["renderer"] != renderers.DRAWIO:
                    nodes_by_index[str(d["index"])] = media_node(
                        filename_to_file_id[d["filename"]], target_page_id
                    )
        else:
            nodes_by_index = {
                str(d["index"]): media_node(filename_to_file_id[d["filename"]], target_page_id) for d in diagrams
            }
        nodes_by_index.update(local_media_nodes)
        final_adf, _ = substitute_drawio(base_adf, nodes_by_index)

        guard_adf(final_adf)
        version = snapshot_version if snapshot_version is not None else get_page_version(confluence, target_page_id)
        _update_page(confluence, target_page_id, title, final_adf, version, snapshot_version)

        result = {
            "method": "rest",
            "pageId": target_page_id,
            "title": title,
            "sizeBytes": adf_body_size(final_adf),
            "diagrams": len(diagrams),
            "attachments": len(filename_to_file_id),
            "uploadedAttachments": len(uploaded_file_ids) + sum(
                len(diagram.get("attachments", [])) for diagram in diagrams
            ),
            "reusedAttachments": len(reused_file_ids),
        }
        return result, final_adf
    except _POST_CREATE_ERRORS as exception:
        if page_id:
            raise
        raise CreatedPageError(target_page_id, exception) from exception


def _publish_text_only(
    base_adf: dict,
    credentials: dict[str, str],
    page_id: str | None,
    space_id: str | None,
    title: str,
    parent_id: str | None = None,
    snapshot_version: int | None = None,
) -> tuple[dict, dict]:
    confluence = get_confluence(credentials)
    if page_id:
        version = snapshot_version if snapshot_version is not None else get_page_version(confluence, page_id)
        _update_page(confluence, page_id, title, base_adf, version, snapshot_version)
        target_page_id = page_id
    else:
        created = create_page_adf(
            confluence, space_id, title, base_adf,
            **({"parent_id": parent_id} if parent_id is not None else {}),
        )
        target_page_id = created["id"]
        if parent_id is not None:
            try:
                verify_page_parent(confluence, target_page_id, parent_id)
            except _POST_CREATE_ERRORS as exception:
                raise CreatedPageError(target_page_id, exception) from exception

    result = {
        "method": "rest",
        "pageId": target_page_id,
        "title": title,
        "sizeBytes": adf_body_size(base_adf),
        "diagrams": 0,
        "attachments": 0,
        "uploadedAttachments": 0,
    }
    return result, base_adf


_GUARD_ERRORS = (RequestException, ApiError, ValueError)
_POST_CREATE_ERRORS = (OSError, RuntimeError, ValueError, KeyError, ApiError, subprocess.SubprocessError)


def _update_page(confluence, page_id: str, title: str, adf: dict, version: int, snapshot_version: int | None) -> None:
    try:
        update_page_adf(confluence, page_id, title, adf, version)
    except RequestException as exception:
        status = getattr(getattr(exception, "response", None), "status_code", None)
        if snapshot_version is not None and status == 409:
            raise RuntimeError("page changed after the table width snapshot; update not published") from None
        raise


def _warn_widths(warnings: list[str]) -> None:
    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)


def _plan_comment_guard(
    credentials: dict[str, str], page_id: str | None, final_adf: dict, live_adf: dict | None = None
) -> tuple[dict | None, dict]:
    """Read which open inline comments this update will detach; never blocks the publish."""
    if not page_id:
        return None, {}
    try:
        return comment_guard.plan(get_confluence(credentials), page_id, final_adf, live_adf), {}
    except _GUARD_ERRORS as exception:
        return None, {"commentGuard": f"failed ({type(exception).__name__})"}


def _apply_comment_guard(guard: dict, credentials: dict[str, str], page_id: str) -> dict:
    """After the publish: post one notice listing the comments the update detached."""
    keys: dict = {}
    if guard["unknownIds"]:
        keys["unknownCommentIds"] = guard["unknownIds"]
    if guard.get("partial"):
        keys["partialCommentRemovals"] = guard["partial"]
    if not guard["orphaned"]:
        return keys
    keys["orphanedComments"] = [{k: c[k] for k in ("id", "markerRef", "selection")} for c in guard["orphaned"]]
    storage = comment_guard.notice_storage(guard["orphaned"], f"{site_url(credentials)}/wiki")
    try:
        keys["orphanNoticeCommentId"] = comment_guard.post_notice(get_confluence(credentials), page_id, storage)
    except _GUARD_ERRORS as exception:
        keys["commentGuard"] = f"notice failed ({type(exception).__name__})"
    return keys


def publish(
    md_path: str,
    config_path: str,
    page_id: str | None,
    space_id: str | None,
    title: str | None,
    assets_dir: str,
    out_path: str,
    mermaid_bg: str = "white",
    parent_id: str | None = None,
    preserve_existing_table_widths: bool = True,
) -> dict:
    """Run extract -> md-to-adf -> create/attach -> substitute -> publish end to end, always
    over REST. Credentials are mandatory; a missing key raises `SystemExit` naming it before
    any page is touched. Always writes the final ADF to `out_path`, pretty-printed
    (`json.dump(..., indent=2)`) so it stays readable through line-truncating file readers.
    """
    renderer = load_renderer(config_path)
    swimlane_drawio_enabled = load_swimlane_drawio_enabled(config_path)

    md_text = Path(md_path).read_text(encoding="utf-8")
    resolved_title = resolve_title(md_text, title)
    processed = strip_ignored_sections(md_text)
    validate_markdown(processed, media=True)
    lint_markdown(processed)
    processed, diagrams = extract_mermaid(processed)
    processed, local_media = extract_local_media(processed, Path(md_path).parent, start_index=len(diagrams))
    table_metadata: dict[int, frozenset[str]] = {}
    width_warnings: list[str] = []
    base_adf = strip_title_heading(
        convert_markdown_to_adf(processed, table_metadata=table_metadata, width_warnings=width_warnings)
    )
    _warn_widths(width_warnings)
    guard_adf(base_adf)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    manifest_path = str(Path(out_path).with_suffix(".manifest.json"))
    # A page with only local attachments and no mermaid fence must not be blocked by an
    # unrelated/unusable diagramRenderer setting.
    drawio_extension_key = None
    if diagrams:
        unavailable = renderers.unavailable_reason(renderer)
        if unavailable:
            raise RuntimeError(unavailable)
        # Resolved up front so a missing key fails before any page is created or updated.
        drawio_extension_key = load_drawio_extension_key(config_path) if renderer == renderers.DRAWIO else None

    credentials = load_credentials(config_path)
    if parent_id is not None:
        confluence = get_confluence(credentials)
        if page_id:
            verify_page_parent(confluence, page_id, parent_id)
        else:
            parent = confluence.get(f"/api/v2/pages/{parent_id}")
            if str(parent.get("spaceId")) != space_id:
                raise ValueError("parent page does not belong to the creation space")
    snapshot_version = None
    live_adf = None
    if page_id and preserve_existing_table_widths and has_tables(base_adf):
        try:
            live_adf, snapshot_version = get_page_snapshot(get_confluence(credentials), page_id)
        except (RequestException, ApiError, KeyError, TypeError, ValueError) as exception:
            status = getattr(getattr(exception, "response", None), "status_code", None)
            if status in {401, 403} or (isinstance(exception, ApiError) and status is None):
                raise RuntimeError(f"cannot read existing table widths ({error_category(exception)})") from None
            warnings = [f"cannot read existing table widths ({error_category(exception)}); using Markdown/default widths"]
        else:
            warnings = preserve_table_widths(base_adf, live_adf, table_metadata)
            guard_adf(base_adf)
        _warn_widths(warnings)
        width_warnings.extend(warnings)

    # Save the merged pre-mutation expectation, including typed media placeholders.
    Path(manifest_path).write_text(json.dumps({"title": resolved_title, "adf": base_adf}, indent=2) + "\n", encoding="utf-8")
    guard, guard_keys = _plan_comment_guard(credentials, page_id, base_adf, live_adf)

    if diagrams or local_media:
        result, final_adf = _publish_with_diagrams(
            base_adf,
            diagrams,
            local_media,
            credentials,
            page_id,
            space_id,
            resolved_title,
            assets_dir,
            mermaid_bg,
            renderer,
            drawio_extension_key,
            swimlane_drawio_enabled,
            parent_id,
            snapshot_version,
        )
    else:
        result, final_adf = _publish_text_only(base_adf, credentials, page_id, space_id, resolved_title, parent_id, snapshot_version)

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(final_adf, f, indent=2)
        f.write("\n")
    if parent_id is not None:
        result["parentId"] = parent_id
    result["renderer"] = renderer
    result["adfPath"] = out_path
    result["manifestPath"] = manifest_path
    if width_warnings:
        result["tableWidthWarnings"] = width_warnings
    Path(manifest_path).write_text(json.dumps({"title": resolved_title, "adf": final_adf}, indent=2) + "\n", encoding="utf-8")
    result.update(guard_keys)
    if guard is not None:
        result.update(_apply_comment_guard(guard, credentials, page_id))
    return result
