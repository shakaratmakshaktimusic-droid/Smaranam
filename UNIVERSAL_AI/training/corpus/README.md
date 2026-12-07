# Local training corpus format

This directory intentionally contains no source texts. Add only material whose
rights and provenance have been checked by a human reviewer.

Create a UTF-8 JSON manifest beside local text files. Each document entry must
contain: a unique stable id, relative path, rights label, rights_verified=true,
and a source citation/catalogue record. The schema is in manifest.schema.json.

Allowed rights labels: public_domain, permission_granted, project_authored.
These labels are not legal advice. Verify jurisdiction, edition/translation
rights and source terms before setting rights_verified. Unknown or unverified
rights are rejected.

Validate and fingerprint a local corpus from UNIVERSAL_AI:
python -m training.corpus_ingest path/to/manifest.json

Train the current from-scratch GRU:
python -m training.train_from_manifest path/to/manifest.json --checkpoint artifacts/local-gru.pt

The loader is offline. It rejects path traversal, duplicate IDs, invalid UTF-8,
unverified rights, oversized files and empty partitions. Whole documents are
assigned to train or validation using a stable SHA-256 split. It reports a
corpus fingerprint and source metadata. Never put private user data here.
