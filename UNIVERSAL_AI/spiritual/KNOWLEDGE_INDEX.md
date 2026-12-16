# Offline spiritual knowledge index

## What is implemented

- `spiritual/knowledge_store.py` stores locally supplied passages in SQLite and a full-text FTS5 index.
- Each result returns source ID, teacher, work title, locator, language, source URL and a SHA-256 hash of the exact indexed passage.
- Exact teacher filtering is supported; speakers are never merged by default.
- Re-importing a passage ID updates its record and search entry.
- SQLite uses a local database file with WAL journaling. The module has no network client and never fetches URLs.
- Import requires explicit `view` and `index` permissions. This is separate from model-training permission: indexing does not authorise training.

## Passage JSONL format

One JSON object per line:

```json
{"passage_id":"local-0001","source_id":"YOUR-CLEARED-SOURCE-ID","teacher":"Exact attributed speaker","work_title":"Work or lecture title","text":"Locally held passage text","locator":"book/chapter/verse or recording timestamp","language":"en","source_url":"https://example.org/item","permitted_operations":["view","index"]}
```

Use only material you are authorised to store and index. Preserve the archive's own title, language and locator. Do not fill in uncertain speaker attribution. Do not set `train` unless the separate rights review explicitly permits model training.

## Run from the UNIVERSAL_AI directory

Index local JSONL:

```sh
python -m spiritual.knowledge_store ingest ./data/knowledge.sqlite3 ./data/cleared-passages.jsonl
```

Search:

```sh
python -m spiritual.knowledge_store search ./data/knowledge.sqlite3 "Krishna remembrance" --teacher "Exact attributed speaker" --limit 5
```

Inspect counts:

```sh
python -m spiritual.knowledge_store stats ./data/knowledge.sqlite3
```

## Current boundary

This is a persistent local retrieval component, not yet connected to an Android app or a generative model. The current source catalogue remains metadata-only; no Vedabase or lecture content has been downloaded, copied, indexed or used for training. Use project-authored synthetic fixtures to test the pipeline until the relevant rights holders grant the required permissions.
