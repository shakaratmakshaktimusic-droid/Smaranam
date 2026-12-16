"""Thin bridge from local knowledge retrieval to a caller-supplied local model.

The model callable is injected by the Android/Python inference runtime. This module
does not load weights, call a cloud API, or access the network.
"""
from __future__ import annotations

from typing import Any, Callable

from .context import build_grounded_context
from .knowledge_store import KnowledgeStore


LocalGenerator = Callable[[str, str], str]


def grounded_response(
    store: KnowledgeStore,
    query: str,
    generate: LocalGenerator,
    *,
    teacher: str | None = None,
    limit: int = 5,
    max_context_characters: int = 6000,
) -> dict[str, Any]:
    """Retrieve evidence, call the injected local generator, and return citations."""
    if not callable(generate):
        raise TypeError("generate must be a callable local-model adapter")
    results = store.search(query, limit=limit, teacher=teacher)
    if not results:
        return {
            "status": "insufficient_evidence",
            "answer": "I could not find relevant material in the locally indexed, rights-cleared sources.",
            "citations": [],
            "retrieved_passage_count": 0,
        }
    grounded = build_grounded_context(results, max_characters=max_context_characters)
    if not grounded["citations"]:
        return {
            "status": "insufficient_evidence",
            "answer": "The matching passages exceed the available context budget; no evidence was sent to the model.",
            "citations": [],
            "retrieved_passage_count": len(results),
        }
    user_prompt = (
        f"Question: {query}\n\n"
        "Use only the evidence below. Cite supported claims with the supplied [n] markers.\n\n"
        f"{grounded['context']}"
    )
    answer = generate(grounded["system_instructions"], user_prompt)
    if not isinstance(answer, str) or not answer.strip():
        raise ValueError("Local model adapter must return a non-empty string")
    return {
        "status": "answered",
        "answer": answer.strip(),
        "citations": grounded["citations"],
        "retrieved_passage_count": len(results),
    }
