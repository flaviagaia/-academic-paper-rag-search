from __future__ import annotations

import json
from pathlib import Path
from tempfile import NamedTemporaryFile

import pandas as pd


PUBLIC_DATASET_REFERENCE = {
    "dataset_name": "Academic paper abstract style corpus",
    "dataset_reference": "Local academic-paper sample inspired by scientific abstracts, methods, and discussion sections.",
    "dataset_note": (
        "This repository uses a compact local research corpus so retrieval, grounding, and citation workflows remain "
        "deterministic and easy to validate without external APIs."
    ),
}


def _atomic_write_csv(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile("w", suffix=".csv", delete=False, dir=path.parent, encoding="utf-8") as tmp_file:
        temp_path = Path(tmp_file.name)
    try:
        df.to_csv(temp_path, index=False)
        temp_path.replace(path)
    finally:
        if temp_path.exists():
            temp_path.unlink()


def _atomic_write_json(payload: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile("w", suffix=".json", delete=False, dir=path.parent, encoding="utf-8") as tmp_file:
        temp_path = Path(tmp_file.name)
    try:
        temp_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        temp_path.replace(path)
    finally:
        if temp_path.exists():
            temp_path.unlink()


def _build_corpus() -> pd.DataFrame:
    rows = [
        {
            "doc_id": "PAPER-1001",
            "paper_title": "Retrieval-Augmented Generation for Educational Question Answering",
            "section_title": "Abstract",
            "authors": "A. Smith; B. Lee",
            "year": 2024,
            "journal": "Journal of Learning Systems",
            "content": (
                "The paper evaluates retrieval-augmented generation for student support scenarios. "
                "Results show grounded retrieval reduces unsupported answers and improves citation quality in educational domains."
            ),
        },
        {
            "doc_id": "PAPER-1002",
            "paper_title": "Chunk Size Effects in Scientific Retrieval Pipelines",
            "section_title": "Methods",
            "authors": "C. Nguyen; D. Patel",
            "year": 2023,
            "journal": "Information Retrieval Review",
            "content": (
                "The authors compare fixed-size and section-aware chunking. "
                "Section-aware chunking preserves discourse structure and improves retrieval precision in scientific corpora."
            ),
        },
        {
            "doc_id": "PAPER-1003",
            "paper_title": "Evaluating Citation Fidelity in RAG Systems",
            "section_title": "Discussion",
            "authors": "E. Romero; F. Chen",
            "year": 2024,
            "journal": "AI Evaluation Quarterly",
            "content": (
                "Citation fidelity depends on both retrieval quality and the answer construction policy. "
                "Systems that force evidence attribution outperform free-form generation on groundedness measures."
            ),
        },
        {
            "doc_id": "PAPER-1004",
            "paper_title": "Vector Search for Scholarly Discovery",
            "section_title": "Abstract",
            "authors": "G. Silva; H. Brown",
            "year": 2022,
            "journal": "Scholarly Search Journal",
            "content": (
                "Dense retrieval improves semantic matching across academic queries, especially when terminology varies between disciplines. "
                "Hybrid ranking remains useful when exact keyword control is also required."
            ),
        },
        {
            "doc_id": "PAPER-1005",
            "paper_title": "Student Helpdesk Automation with Grounded AI",
            "section_title": "Results",
            "authors": "I. Costa; J. Miller",
            "year": 2023,
            "journal": "Education Technology Practice",
            "content": (
                "Grounded assistants reduce escalation volume when they can cite policy sections and assignment instructions. "
                "However, confidence controls and limitation notices remain necessary for safe deployment."
            ),
        },
        {
            "doc_id": "PAPER-1006",
            "paper_title": "Benchmarking Academic Search Interfaces",
            "section_title": "Conclusion",
            "authors": "K. Evans; L. Rocha",
            "year": 2021,
            "journal": "Digital Research Interfaces",
            "content": (
                "Search interfaces for scholarly users benefit from transparent ranking, citation metadata, and short answer summaries. "
                "The best-performing systems support both exploration and evidence inspection."
            ),
        },
        {
            "doc_id": "PAPER-1007",
            "paper_title": "Hallucination Mitigation in Domain-Specific LLM Applications",
            "section_title": "Abstract",
            "authors": "M. Johnson; N. Almeida",
            "year": 2024,
            "journal": "Applied GenAI Review",
            "content": (
                "Domain-specific LLM applications reduce hallucination risk by constraining answers to retrieved evidence. "
                "Structured prompts and citation requirements further improve trustworthiness."
            ),
        },
        {
            "doc_id": "PAPER-1008",
            "paper_title": "Design Patterns for Production RAG APIs",
            "section_title": "Methods",
            "authors": "O. Rivera; P. Kumar",
            "year": 2024,
            "journal": "Software Systems for AI",
            "content": (
                "Production RAG APIs benefit from separating ingestion, retrieval, reranking, and answer generation. "
                "Observability should include query traces, retrieval hits, confidence signals, and latency breakdown."
            ),
        },
    ]
    return pd.DataFrame(rows)


def ensure_corpus(base_dir: str | Path) -> dict[str, str]:
    base_path = Path(base_dir)
    corpus_path = base_path / "data" / "raw" / "academic_papers_corpus.csv"
    reference_path = base_path / "data" / "raw" / "public_dataset_reference.json"

    corpus_df = _build_corpus()
    _atomic_write_csv(corpus_df, corpus_path)
    _atomic_write_json(PUBLIC_DATASET_REFERENCE, reference_path)

    return {
        "corpus_path": str(corpus_path),
        "reference_path": str(reference_path),
    }
