from __future__ import annotations

from pathlib import Path

from src.retrieval import search_papers


def build_grounded_academic_answer(base_dir: str | Path, query: str, top_k: int = 3) -> dict:
    _, hits = search_papers(base_dir, query=query, top_k=top_k)
    primary = hits[0]
    secondary = hits[1] if len(hits) > 1 else None

    answer_parts = [
        (
            f"Based on {primary.paper_title} ({primary.year}), {primary.content}"
        )
    ]
    if secondary and secondary.similarity >= 0.15:
        answer_parts.append(
            f"Supporting evidence from {secondary.paper_title} ({secondary.year}): {secondary.content}"
        )

    confidence = round(min(max(primary.similarity * 1.9, 0.0), 0.99), 4)
    limitation_note = (
        "This answer is grounded only in the local academic-paper corpus bundled with the MVP. "
        "A production scholarly search system should incorporate a larger index, document freshness, and citation graph signals."
    )

    return {
        "query": query,
        "answer": " ".join(answer_parts),
        "confidence": confidence,
        "sources": [
            {
                "doc_id": item.doc_id,
                "paper_title": item.paper_title,
                "section_title": item.section_title,
                "authors": item.authors,
                "year": item.year,
                "journal": item.journal,
                "similarity": item.similarity,
            }
            for item in hits
        ],
        "limitation_note": limitation_note,
    }
