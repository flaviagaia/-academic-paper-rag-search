from __future__ import annotations

import json
from pathlib import Path

from src.generation import build_grounded_academic_answer
from src.sample_data import ensure_corpus


DEFAULT_QUERY = "How do grounded RAG systems reduce hallucinations and improve citation quality?"


def run_pipeline(base_dir: str | Path, query: str = DEFAULT_QUERY) -> dict:
    base_path = Path(base_dir)
    dataset = ensure_corpus(base_path)
    response = build_grounded_academic_answer(base_path, query=query, top_k=3)

    processed_dir = base_path / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)
    report_path = processed_dir / "academic_rag_search_report.json"
    report_path.write_text(json.dumps(response, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "dataset_source": "academic_paper_local_sample",
        "public_dataset_reference": dataset["reference_path"],
        "document_count": 8,
        "query": query,
        "top_source": response["sources"][0]["doc_id"],
        "top_similarity": response["sources"][0]["similarity"],
        "confidence": response["confidence"],
        "report_artifact": str(report_path),
    }
