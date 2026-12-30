from __future__ import annotations

import base64
import re
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any, BinaryIO, Union

from ._errors import ApiError, ValidationError

FileInput = Union["FileUpload", bytes, bytearray, BinaryIO]


@dataclass(frozen=True)
class FileUpload:
    """Represents a file payload for multipart/form-data upload endpoints."""

    filename: str
    content: bytes
    content_type: str | None = None

    def as_httpx_tuple(self) -> tuple[str, bytes] | tuple[str, bytes, str]:
        if self.content_type:
            return (self.filename, self.content, self.content_type)
        return (self.filename, self.content)


@dataclass(frozen=True)
class BinaryFile:
    """Represents a downloaded binary document (PDF, XML, ZIP, etc.)."""

    data: bytes
    filename: str | None = None
    content_type: str | None = None

    def save(self, destination: str | Path) -> Path:
        """Write binary contents to disk and return the resolved path."""
        target = Path(destination)
        target.write_bytes(self.data)
        return target


def coerce_file_upload(
    value: FileInput,
    *,
    default_filename: str,
    default_content_type: str | None = None,
) -> FileUpload:
    """Normalize FileUpload, bytes, bytearray, or BinaryIO into a FileUpload."""
    if isinstance(value, FileUpload):
        return value
    if isinstance(value, bytes):
        return FileUpload(
            filename=default_filename,
            content=value,
            content_type=default_content_type,
        )
    if isinstance(value, bytearray):
        return FileUpload(
            filename=default_filename,
            content=bytes(value),
            content_type=default_content_type,
        )
    if hasattr(value, "read"):
        raw = value.read()
        if isinstance(raw, str):
            raw_bytes = raw.encode("utf-8")
        elif isinstance(raw, (bytes, bytearray)):
            raw_bytes = bytes(raw)
        else:
            raise ValidationError("File-like object read() must return bytes.")
        name = getattr(value, "name", None)
        filename = Path(name).name if isinstance(name, (str, Path)) and name else default_filename
        return FileUpload(
            filename=filename,
            content=raw_bytes,
            content_type=default_content_type,
        )
    raise ValidationError(
        f"Expected FileUpload, bytes, bytearray, or file-like object; got {type(value).__name__}."
    )


def decode_base64_file(
    encoded: str,
    *,
    filename: str | None = None,
    content_type: str | None = None,
) -> BinaryFile:
    """Decode a base64-encoded file string into a BinaryFile."""
    cleaned = encoded.strip()
    if cleaned.startswith("data:") and "," in cleaned:
        cleaned = cleaned.split(",", 1)[1]
    try:
        raw = base64.b64decode(cleaned)
    except Exception as exc:
        raise ApiError(f"Failed to decode base64 file content: {exc}") from exc
    return BinaryFile(data=raw, filename=filename, content_type=content_type)


def parse_content_disposition_filename(headers: Mapping[str, str] | None) -> str | None:
    """Extract filename from a Content-Disposition header if present."""
    if not headers:
        return None
    header_val: str | None = None
    for k, v in headers.items():
        if k.lower() == "content-disposition":
            header_val = v
            break
    if not header_val:
        return None
    match = re.search(r'filename="?([^";]+)"?', header_val)
    return match.group(1).strip() if match else None


def extract_binary_file(
    payload: Any,
    *,
    preferred_type: str | None = None,
    default_filename: str | None = None,
    default_content_type: str | None = None,
    headers: Mapping[str, str] | None = None,
) -> BinaryFile:
    """Extract a BinaryFile from raw bytes or any gigstack API v2 base64 JSON file shape."""
    if isinstance(payload, (bytes, bytearray)):
        header_ct: str | None = None
        if headers:
            for k, v in headers.items():
                if k.lower() == "content-type":
                    header_ct = v.split(";", 1)[0].strip()
                    break
        return BinaryFile(
            data=bytes(payload),
            filename=parse_content_disposition_filename(headers) or default_filename,
            content_type=header_ct or default_content_type,
        )

    if isinstance(payload, list):
        item = _select_file_item(payload, preferred_type=preferred_type)
        if item is not None:
            return _decode_file_dict(
                item,
                default_filename=default_filename,
                default_content_type=default_content_type,
            )

    if isinstance(payload, Mapping):
        if isinstance(payload.get("files"), list):
            item = _select_file_item(payload["files"], preferred_type=preferred_type)
            if item is not None:
                return _decode_file_dict(
                    item,
                    default_filename=default_filename,
                    default_content_type=default_content_type,
                )
        if isinstance(payload.get("content"), str):
            return _decode_file_dict(
                payload,
                default_filename=default_filename,
                default_content_type=default_content_type,
            )
        if isinstance(payload.get("pdf"), str):
            return decode_base64_file(
                payload["pdf"],
                filename=payload.get("filename") or default_filename,
                content_type=payload.get("content_type")
                or default_content_type
                or "application/pdf",
            )
        if isinstance(payload.get("xml"), str):
            xml_val = payload["xml"]
            if xml_val.lstrip().startswith("<"):
                return BinaryFile(
                    data=xml_val.encode("utf-8"),
                    filename=payload.get("filename") or default_filename,
                    content_type=default_content_type or "application/xml",
                )
            return decode_base64_file(
                xml_val,
                filename=payload.get("filename") or default_filename,
                content_type=default_content_type or "application/xml",
            )

    raise ApiError("Response did not contain downloadable file content.")


def _select_file_item(
    items: list[Any],
    *,
    preferred_type: str | None = None,
) -> Mapping[str, Any] | None:
    dict_items = [item for item in items if isinstance(item, Mapping)]
    if not dict_items:
        return None
    if preferred_type:
        needle = preferred_type.lower()
        for item in dict_items:
            mime = str(item.get("type") or item.get("content_type") or "").lower()
            name = str(item.get("filename") or "").lower()
            if needle in mime or name.endswith(f".{needle}"):
                return item
    return dict_items[0]


def _decode_file_dict(
    item: Mapping[str, Any],
    *,
    default_filename: str | None = None,
    default_content_type: str | None = None,
) -> BinaryFile:
    content = item.get("content")
    if not isinstance(content, str):
        raise ApiError("File item is missing string 'content' field.")
    filename = item.get("filename")
    resolved_filename = filename if isinstance(filename, str) and filename else default_filename
    ct = item.get("content_type") or item.get("type")
    resolved_ct = ct if isinstance(ct, str) and ct else default_content_type
    return decode_base64_file(content, filename=resolved_filename, content_type=resolved_ct)
