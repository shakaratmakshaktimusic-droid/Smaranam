"""Strict validator for the metadata-only spiritual source catalogue."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

_ALLOWED_OPERATIONS = {
    "view", "quote", "download", "store", "index", "transform", "train", "redistribute"
}
_TRAINING_RIGHTS = {"public_domain_verified", "open_licence_verified", "permission_granted"}
_REQUIRED_FIELDS = {
    "source_id", "teacher", "collection", "tradition", "source_class", "url",
    "attribution_status", "rights_status", "permitted_operations",
    "training_cleared", "notes",
}


def validate_catalogue(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict) or data.get("catalogue_version") != 1:
        raise ValueError("Unsupported or malformed source catalogue")
    if not isinstance(data.get("reviewed_at"), str) or not isinstance(data.get("records"), list):
        raise ValueError("Catalogue needs reviewed_at and a records list")
    if not data["records"]:
        raise ValueError("Source catalogue must contain at least one record")

    seen: set[str] = set()
    for record in data["records"]:
        if not isinstance(record, dict) or not _REQUIRED_FIELDS.issubset(record):
            raise ValueError("Each source record must contain all required metadata fields")
        source_id = record["source_id"]
        if not isinstance(source_id, str) or not source_id.strip() or source_id in seen:
            raise ValueError("Source IDs must be unique, non-empty strings")
        seen.add(source_id)
        for field in ("teacher", "collection", "tradition", "source_class", "attribution_status", "notes"):
            if not isinstance(record[field], str) or not record[field].strip():
                raise ValueError(f"Source record {source_id!r} needs non-empty {field}")
        parsed = urlparse(record["url"]) if isinstance(record["url"], str) else None
        if parsed is None or parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError(f"Source record {source_id!r} needs an HTTP(S) source URL")
        operations = record["permitted_operations"]
        if (not isinstance(operations, list)
                or any(operation not in _ALLOWED_OPERATIONS for operation in operations)
                or len(operations) != len(set(operations))):
            raise ValueError(f"Source record {source_id!r} has invalid permitted_operations")
        cleared = record["training_cleared"]
        if not isinstance(cleared, bool):
            raise ValueError(f"Source record {source_id!r} needs a boolean training_cleared")
        if cleared:
            if "train" not in operations or record["rights_status"] not in _TRAINING_RIGHTS:
                raise ValueError(f"Source record {source_id!r} lacks explicit training rights")
        elif "train" in operations:
            raise ValueError(f"Source record {source_id!r} cannot list train when training_cleared is false")
    return data


def load_catalogue(path: str | Path) -> dict[str, Any]:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read source catalogue: {exc}") from exc
    return validate_catalogue(data)
