"""Small offline lexical retrieval with explicit source provenance and rights checks.

This module never downloads content. Callers provide locally held passage records.
Only records explicitly permitted for both viewing and indexing are searchable.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from typing import Any, Iterable

_TOKEN = re.compile(r"[\w']+", re.UNICODE)


def _tokens(value: str) -> list[str]:
    return [token.casefold() for token in _TOKEN.findall(value)]


def _validate_passage(item: Any) -> None:
    required = ("passage_id", "source_id", "teacher", "work_title", "text", "locator", "permitted_operations")
    if not isinstance(item, dict) or any(key not in item for key in required):
        raise ValueError("Each passage needs identity, attribution, text, locator and rights metadata")
    for key in required[:-1]:
        if not isinstance(item[key], str) or not item[key].strip():
            raise ValueError(f"Passage field {key} must be a non-empty string")
    operations = item["permitted_operations"]
    if not isinstance(operations, list) or any(not isinstance(op, str) for op in operations):
        raise ValueError("permitted_operations must be a list of strings")
    if "view" not in operations or "index" not in operations:
        raise ValueError("Passage is not explicitly cleared for local viewing and indexing")


def search_passages(passages: Iterable[dict[str, Any]], query: str, limit: int = 5,
                    teacher: str | None = None) -> list[dict[str, Any]]:
    """Return BM25-ranked passages with source and locator citations."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be non-empty")
    if not isinstance(limit, int) or limit < 1 or limit > 50:
        raise ValueError("limit must be between 1 and 50")
    docs = list(passages)
    for item in docs:
        _validate_passage(item)
    if teacher is not None:
        docs = [item for item in docs if item["teacher"].casefold() == teacher.casefold()]
    query_terms = _tokens(query)
    if not query_terms or not docs:
        return []
    token_docs = [_tokens(item["text"]) for item in docs]
    lengths = [len(tokens) for tokens in token_docs]
    average_length = sum(lengths) / max(1, len(lengths))
    document_frequency: Counter[str] = Counter()
    for tokens in token_docs:
        document_frequency.update(set(tokens))
    total = len(docs)
    k1, b = 1.2, 0.75
    ranked = []
    for item, tokens, length in zip(docs, token_docs, lengths):
        frequencies = Counter(tokens)
        score = 0.0
        for term in query_terms:
            frequency = frequencies[term]
            if not frequency:
                continue
            idf = math.log(1 + (total - document_frequency[term] + 0.5) /
                           (document_frequency[term] + 0.5))
            denominator = frequency + k1 * (1 - b + b * length / max(1.0, average_length))
            score += idf * frequency * (k1 + 1) / denominator
        if score > 0:
            ranked.append((score, item))
    ranked.sort(key=lambda pair: (-pair[0], pair[1]["passage_id"]))
    return [
        {
            "score": round(score, 6),
            "passage_id": item["passage_id"],
            "text": item["text"],
            "citation": {
                "source_id": item["source_id"],
                "teacher": item["teacher"],
                "work_title": item["work_title"],
                "locator": item["locator"],
            },
        }
        for score, item in ranked[:limit]
    ]
