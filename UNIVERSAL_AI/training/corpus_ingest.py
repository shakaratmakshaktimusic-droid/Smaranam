"""Offline, rights-gated local text corpus ingestion; never downloads content."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from typing import Any
from .data import CorpusSplits, split_document_corpus

ALLOWED_RIGHTS = {"public_domain", "permission_granted", "project_authored"}
DEFAULT_MAX_DOCUMENT_BYTES = 2 * 1024 * 1024
DEFAULT_MAX_TOTAL_BYTES = 20 * 1024 * 1024
DEFAULT_MAX_DOCUMENTS = 1000

def load_local_corpus(manifest_path: str | Path, validation_fraction: float = 0.2,
                      max_document_bytes: int = DEFAULT_MAX_DOCUMENT_BYTES,
                      max_total_bytes: int = DEFAULT_MAX_TOTAL_BYTES,
                      max_documents: int = DEFAULT_MAX_DOCUMENTS) -> tuple[CorpusSplits, dict[str, Any]]:
    manifest_path = Path(manifest_path).resolve()
    root = manifest_path.parent
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries = manifest.get("documents")
    if not isinstance(entries, list) or len(entries) < 3:
        raise ValueError("Manifest must contain at least three document entries")
    if len(entries) > max_documents:
        raise ValueError("Manifest exceeds the document-count safety limit")
    if not 0.0 < validation_fraction < 0.5:
        raise ValueError("validation_fraction must be between 0 and 0.5")
    seen_ids: set[str] = set()
    train_docs: list[bytes] = []
    validation_docs: list[bytes] = []
    accepted: list[dict[str, str]] = []
    total_bytes = 0
    validation_threshold = int(validation_fraction * (2**256 - 1))
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("Each manifest document must be an object")
        doc_id, rel_path = entry.get("id"), entry.get("path")
        rights, source = entry.get("rights"), entry.get("source")
        if not isinstance(doc_id, str) or not doc_id.strip() or doc_id in seen_ids:
            raise ValueError("Every document needs a unique, non-empty id")
        seen_ids.add(doc_id)
        if rights not in ALLOWED_RIGHTS or entry.get("rights_verified") is not True:
            raise ValueError(f"Document {doc_id!r} lacks verified permitted rights")
        permitted_operations = entry.get("permitted_operations")
        if (not isinstance(permitted_operations, list)
                or any(not isinstance(operation, str) for operation in permitted_operations)
                or "train" not in permitted_operations):
            raise ValueError(
                f"Document {doc_id!r} is not explicitly cleared for model training"
            )
        if not isinstance(source, str) or not source.strip():
            raise ValueError(f"Document {doc_id!r} needs source provenance")
        if not isinstance(rel_path, str) or not rel_path.strip():
            raise ValueError(f"Document {doc_id!r} needs a relative path")
        path = (root / rel_path).resolve()
        if root not in path.parents or not path.is_file():
            raise ValueError(f"Document path for {doc_id!r} must be a file inside the corpus directory")
        size = path.stat().st_size
        if size < 1 or size > max_document_bytes:
            raise ValueError(f"Document {doc_id!r} is empty or exceeds the per-document limit")
        total_bytes += size
        if total_bytes > max_total_bytes:
            raise ValueError("Corpus exceeds the total byte safety limit")
        raw = path.read_bytes()
        raw.decode("utf-8", errors="strict")
        split_key = int.from_bytes(hashlib.sha256(doc_id.encode("utf-8")).digest(), "big")
        (validation_docs if split_key <= validation_threshold else train_docs).append(raw)
        accepted.append({"id": doc_id, "path": rel_path, "rights": rights, "permitted_operations": permitted_operations, "source": source})
    if not train_docs or not validation_docs:
        raise ValueError("Stable document split produced an empty partition; add documents or adjust validation_fraction")
    splits = split_document_corpus(train_docs, validation_docs)
    metadata = {
        "manifest_version": manifest.get("version", 1),
        "accepted_document_count": len(accepted),
        "train_document_count": len(train_docs),
        "validation_document_count": len(validation_docs),
        "byte_count": splits.byte_count,
        "corpus_sha256": splits.sha256,
        "split_policy": "stable SHA-256 of document ID; whole documents are held out",
        "documents": accepted,
        "network_access": "none",
    }
    return splits, metadata

def main() -> None:
    parser = argparse.ArgumentParser(description="Validate and fingerprint a local rights-cleared text corpus")
    parser.add_argument("manifest", help="Path to the local corpus manifest JSON")
    parser.add_argument("--validation-fraction", type=float, default=0.2)
    args = parser.parse_args()
    _, metadata = load_local_corpus(args.manifest, validation_fraction=args.validation_fraction)
    print(json.dumps(metadata, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
