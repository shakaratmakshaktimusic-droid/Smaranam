"""Persistent offline SQLite/FTS5 store for rights-cleared spiritual passages.

No network access. Import is explicit and local; only passages carrying both
'view' and 'index' permissions are stored. Original source attribution is retained.
"""
from __future__ import annotations

import argparse
import json
import sqlite3
from pathlib import Path
from typing import Any, Iterable

from .retrieval import _validate_passage


class KnowledgeStore:
    def __init__(self, database: str | Path, source_catalogue: str | Path | None = None):
        self.database = str(database)
        default_catalogue = Path(__file__).with_name("source-catalogue.json")
        self.source_catalogue = Path(source_catalogue) if source_catalogue else default_catalogue
        catalogue_data = json.loads(self.source_catalogue.read_text(encoding="utf-8"))
        records = catalogue_data.get("records")
        if not isinstance(records, list):
            raise ValueError("Source catalogue must contain a records list")
        self.source_permissions = {}
        for source in records:
            source_id = source.get("source_id")
            operations = source.get("permitted_operations")
            if not isinstance(source_id, str) or not isinstance(operations, list):
                raise ValueError("Every source catalogue record needs source_id and permitted_operations")
            if source_id in self.source_permissions:
                raise ValueError(f"Duplicate source catalogue ID: {source_id}")
            self.source_permissions[source_id] = set(operations)
        self.connection = sqlite3.connect(self.database)
        self.connection.row_factory = sqlite3.Row
        self._initialise()

    def _initialise(self) -> None:
        self.connection.executescript("""
            PRAGMA journal_mode=WAL;
            PRAGMA foreign_keys=ON;
            CREATE TABLE IF NOT EXISTS passages (
                passage_id TEXT PRIMARY KEY,
                source_id TEXT NOT NULL,
                teacher TEXT NOT NULL,
                work_title TEXT NOT NULL,
                text TEXT NOT NULL,
                locator TEXT NOT NULL,
                language TEXT NOT NULL DEFAULT 'und',
                source_url TEXT NOT NULL DEFAULT '',
                content_sha256 TEXT NOT NULL,
                permitted_operations TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE INDEX IF NOT EXISTS idx_passages_teacher ON passages(teacher);
            CREATE INDEX IF NOT EXISTS idx_passages_source ON passages(source_id);
            CREATE VIRTUAL TABLE IF NOT EXISTS passage_fts USING fts5(
                passage_id UNINDEXED, teacher, work_title, text,
                tokenize='unicode61 remove_diacritics 2'
            );
        """)
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()

    def __enter__(self) -> "KnowledgeStore":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def ingest(self, passages: Iterable[dict[str, Any]]) -> int:
        """Validate all records first, then atomically insert/update the index."""
        records = list(passages)
        seen: set[str] = set()
        prepared = []
        import hashlib
        for item in records:
            _validate_passage(item)
            pid = item["passage_id"]
            if pid in seen:
                raise ValueError(f"Duplicate passage_id in import batch: {pid}")
            seen.add(pid)
            operations = set(item["permitted_operations"])
            source_id = item["source_id"]
            approved = self.source_permissions.get(source_id)
            if approved is None:
                raise ValueError(f"Passage {pid!r} references unknown source ID {source_id!r}")
            if not {"view", "index"}.issubset(approved):
                raise ValueError(f"Source {source_id!r} is not cleared for viewing and indexing")
            if not operations.issubset(approved):
                raise ValueError(f"Passage {pid!r} claims operations not approved by its source catalogue")
            content = item["text"]
            prepared.append((
                pid, item["source_id"], item["teacher"], item["work_title"], content,
                item["locator"], item.get("language", "und"), item.get("source_url", ""),
                hashlib.sha256(content.encode("utf-8")).hexdigest(),
                json.dumps(sorted(operations)),
            ))
        with self.connection:
            for row in prepared:
                pid = row[0]
                self.connection.execute("DELETE FROM passage_fts WHERE passage_id=?", (pid,))
                self.connection.execute("""
                    INSERT INTO passages (
                        passage_id,source_id,teacher,work_title,text,locator,language,
                        source_url,content_sha256,permitted_operations
                    ) VALUES (?,?,?,?,?,?,?,?,?,?)
                    ON CONFLICT(passage_id) DO UPDATE SET
                        source_id=excluded.source_id, teacher=excluded.teacher,
                        work_title=excluded.work_title, text=excluded.text,
                        locator=excluded.locator, language=excluded.language,
                        source_url=excluded.source_url, content_sha256=excluded.content_sha256,
                        permitted_operations=excluded.permitted_operations
                """, row)
                self.connection.execute(
                    "INSERT INTO passage_fts(passage_id,teacher,work_title,text) VALUES (?,?,?,?)",
                    (row[0], row[2], row[3], row[4]),
                )
        return len(prepared)

    def search(self, query: str, limit: int = 5, teacher: str | None = None) -> list[dict[str, Any]]:
        if not isinstance(query, str) or not query.strip():
            raise ValueError("query must be non-empty")
        if not isinstance(limit, int) or not 1 <= limit <= 50:
            raise ValueError("limit must be between 1 and 50")
        # Quote each token to avoid allowing user input to inject FTS operators.
        import re
        terms = re.findall(r"[\w']+", query, flags=re.UNICODE)
        if not terms:
            return []
        match_query = " AND ".join('"' + term.replace('"', '""') + '"' for term in terms)
        sql = """
            SELECT p.*, bm25(passage_fts, 0.0, 1.0, 0.5, 1.0) AS rank
            FROM passage_fts
            JOIN passages p ON p.passage_id=passage_fts.passage_id
            WHERE passage_fts MATCH ?
        """
        args: list[Any] = [match_query]
        if teacher is not None:
            sql += " AND p.teacher = ? COLLATE NOCASE"
            args.append(teacher)
        sql += " ORDER BY rank ASC, p.passage_id ASC LIMIT ?"
        args.append(limit)
        rows = self.connection.execute(sql, args).fetchall()
        return [{
            "passage_id": row["passage_id"],
            "text": row["text"],
            "citation": {
                "source_id": row["source_id"],
                "teacher": row["teacher"],
                "work_title": row["work_title"],
                "locator": row["locator"],
                "language": row["language"],
                "source_url": row["source_url"],
                "content_sha256": row["content_sha256"],
            },
            "rank": round(float(row["rank"]), 6),
        } for row in rows]

    def stats(self) -> dict[str, int]:
        return {
            "passage_count": self.connection.execute("SELECT COUNT(*) FROM passages").fetchone()[0],
            "source_count": self.connection.execute("SELECT COUNT(DISTINCT source_id) FROM passages").fetchone()[0],
        }


def read_jsonl(path: str | Path) -> list[dict[str, Any]]:
    records = []
    with Path(path).open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_number}: {exc}") from exc
    return records


def main() -> None:
    parser = argparse.ArgumentParser(description="Offline source-attributed spiritual knowledge index")
    sub = parser.add_subparsers(dest="command", required=True)
    ingest = sub.add_parser("ingest", help="Index a local JSONL file")
    ingest.add_argument("database")
    ingest.add_argument("jsonl")
    ingest.add_argument("--source-catalogue", help="Rights-reviewed source catalogue JSON; defaults to spiritual/source-catalogue.json")
    search = sub.add_parser("search", help="Search the local index")
    search.add_argument("database")
    search.add_argument("query")
    search.add_argument("--teacher")
    search.add_argument("--limit", type=int, default=5)
    stats = sub.add_parser("stats", help="Show local index counts")
    stats.add_argument("database")
    args = parser.parse_args()
    with KnowledgeStore(args.database, getattr(args, "source_catalogue", None)) as store:
        if args.command == "ingest":
            print(json.dumps({"indexed": store.ingest(read_jsonl(args.jsonl)), **store.stats()}))
        elif args.command == "search":
            print(json.dumps(store.search(args.query, args.limit, args.teacher), ensure_ascii=False, indent=2))
        else:
            print(json.dumps(store.stats()))


if __name__ == "__main__":
    main()
