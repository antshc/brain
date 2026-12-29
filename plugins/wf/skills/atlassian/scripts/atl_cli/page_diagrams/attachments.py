"""Attachment upload + fileId read-back (I/O: Confluence REST v1 under `/wiki`, via the
client from `confluence_client.py`).

Only touches `confluence`; tested by passing a stub with `put`/`get`.
"""
from __future__ import annotations

import mimetypes
from typing import Any

from requests.exceptions import RequestException

_UPLOAD_HEADERS = {"X-Atlassian-Token": "no-check", "Accept": "application/json"}


def attach_file(confluence: Any, path: str, filename: str, page_id: str) -> object:
    """Create the attachment, or add a new version of a same-named one (`PUT .../child/attachment`)."""
    content_type = mimetypes.guess_type(filename)[0] or "application/octet-stream"
    with open(path, "rb") as handle:
        return confluence.put(
            f"/rest/api/content/{page_id}/child/attachment",
            headers=_UPLOAD_HEADERS,
            files={"file": (filename, handle, content_type)},
            data={"minorEdit": "true"},
        )


def _file_ids(payload: object) -> dict[str, str]:
    if not isinstance(payload, dict):
        return {}
    results = payload.get("results")
    items = results if isinstance(results, list) else [payload]
    ids: dict[str, str] = {}
    for item in items:
        if not isinstance(item, dict) or not isinstance(item.get("title"), str):
            continue
        file_id = item.get("fileId")
        extensions = item.get("extensions")
        if not isinstance(file_id, str) and isinstance(extensions, dict):
            file_id = extensions.get("fileId")
        if isinstance(file_id, str) and file_id:
            ids[item["title"]] = file_id
    attachment = payload.get("attachment")
    if isinstance(attachment, dict):
        ids.update(_file_ids(attachment))
    data = payload.get("data")
    if isinstance(data, dict):
        ids.update(_file_ids(data))
    return ids


def _read_v2_file_ids(confluence: Any, page_id: str, filenames: set[str]) -> dict[str, str]:
    response = confluence.get(
        f"/api/v2/pages/{page_id}/attachments",
        params={"limit": 200},
    )
    return {
        filename: file_id
        for filename, file_id in _file_ids(response).items()
        if filename in filenames
    }


def _read_legacy_file_ids(confluence: Any, page_id: str, filenames: set[str]) -> dict[str, str]:
    response = confluence.get(
        f"/rest/api/content/{page_id}/child/attachment",
        params={"expand": "extensions.fileId", "limit": 200},
    )
    return {
        filename: file_id
        for filename, file_id in _file_ids(response).items()
        if filename in filenames
    }


def upload_files(confluence: Any, page_id: str, files: list[dict]) -> dict:
    """Upload every `{"path", "filename"}` entry, then re-read metadata for the media-service
    fileIds. Returns {filename: fileId}. Re-uploading a same-named file creates a new
    attachment *version*, so the fileId is never cached across runs — always read back after
    upload.
    """
    if not files:
        return {}

    requested_names = {file["filename"] for file in files}
    file_ids: dict[str, str] = {}
    for file in files:
        response = attach_file(confluence, file["path"], file["filename"], page_id)
        file_ids.update(
            {
                filename: file_id
                for filename, file_id in _file_ids(response).items()
                if filename == file["filename"]
            }
        )

    if requested_names - file_ids.keys():
        try:
            file_ids.update(_read_v2_file_ids(confluence, page_id, requested_names))
        except RequestException as exception:
            status = getattr(getattr(exception, "response", None), "status_code", None)
            if status not in {404, 410}:
                raise
            file_ids.update(_read_legacy_file_ids(confluence, page_id, requested_names))
    for f in files:
        if f["filename"] not in file_ids:
            raise RuntimeError(f"Uploaded attachment {f['filename']!r} not found on re-read")
    return file_ids


def upload_diagrams(confluence: Any, page_id: str, diagrams: list[dict]) -> dict:
    """Upload every file the renderer produced, then re-read metadata for the media-service fileIds.

    Reads each diagram's `attachments` list rather than a single `filename`, because the
    count varies by renderer: one PNG for `png`, two files for `drawio`, none for `mermaid`
    when the macro carries the source inline. A renderer that attaches nothing is a normal
    case and skips the round trip entirely.

    Returns {filename: fileId}. Re-uploading a same-named file creates a new attachment
    *version*, so the fileId is never cached across runs — always read back after upload.
    """
    return upload_files(confluence, page_id, [a for d in diagrams for a in d.get("attachments", [])])
