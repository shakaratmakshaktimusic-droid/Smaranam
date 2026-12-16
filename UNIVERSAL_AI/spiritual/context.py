"""Build bounded, citation-preserving context for a local language model.

This adapter only formats retrieved passages. It does not call a model, network,
or external API. The caller remains responsible for displaying citations.
"""
from __future__ import annotations

from typing import Any


def build_grounded_context(results: list[dict[str, Any]], max_characters: int = 6000) -> dict[str, Any]:
    if not isinstance(max_characters, int) or max_characters < 1:
        raise ValueError("max_characters must be a positive integer")
    blocks: list[str] = []
    citations: list[dict[str, str]] = []
    used = 0
    for result in results:
        citation = result.get("citation")
        if not isinstance(citation, dict):
            raise ValueError("Every retrieved result must include citation metadata")
        required = ("source_id", "teacher", "work_title", "locator")
        if any(not isinstance(citation.get(key), str) or not citation[key].strip() for key in required):
            raise ValueError("Citation is missing source, teacher, work title or locator")
        passage = result.get("text")
        if not isinstance(passage, str) or not passage.strip():
            raise ValueError("Retrieved passage text must be non-empty")
        citation_id = f"[{len(citations) + 1}]"
        header = (
            f"{citation_id} Teacher: {citation['teacher']} | "
            f"Work: {citation['work_title']} | Source: {citation['source_id']} | "
            f"Locator: {citation['locator']}"
        )
        block = header + "\n" + passage.strip()
        extra = len(block) + (2 if blocks else 0)
        if used + extra > max_characters:
            remaining = max_characters - used - (2 if blocks else 0)
            if remaining <= len(header) + 2:
                break
            block = header + "\n" + passage.strip()[:remaining - len(header) - 1]
            extra = len(block) + (2 if blocks else 0)
        blocks.append(block)
        used += extra
        citations.append({
            "citation_id": citation_id,
            "source_id": citation["source_id"],
            "teacher": citation["teacher"],
            "work_title": citation["work_title"],
            "locator": citation["locator"],
        })
        if used >= max_characters:
            break
    instructions = (
        "Answer only from the supplied evidence. Keep each teacher's statements distinct. "
        "Do not attribute one teacher's words or interpretations to another. "
        "If the evidence is insufficient, say so. Preserve citation markers such as [1] "
        "beside the claims they support. Do not invent quotations, verses, dates or locators."
    )
    return {
        "system_instructions": instructions,
        "context": "\n\n".join(blocks),
        "citations": citations,
        "included_passage_count": len(citations),
        "character_count": used,
    }
