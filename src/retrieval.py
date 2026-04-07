from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.sample_data import ensure_corpus


@dataclass
class PaperHit:
    doc_id: str
    paper_title: str
    section_title: str
    authors: str
    year: int
    journal: str
    content: str
    similarity: float


def search_papers(base_dir: str | Path, query: str, top_k: int = 3) -> tuple[pd.DataFrame, list[PaperHit]]:
    dataset = ensure_corpus(base_dir)
    corpus = pd.read_csv(dataset["corpus_path"])

    search_text = (
        corpus["paper_title"].fillna("")
        + " "
        + corpus["section_title"].fillna("")
        + " "
        + corpus["journal"].fillna("")
        + " "
        + corpus["content"].fillna("")
    )
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    matrix = vectorizer.fit_transform(search_text)
    query_vector = vectorizer.transform([query])
    similarities = cosine_similarity(query_vector, matrix).ravel()

    corpus = corpus.copy()
    corpus["similarity"] = similarities
    ranked = corpus.sort_values("similarity", ascending=False).head(top_k)

    hits = [
        PaperHit(
            doc_id=row.doc_id,
            paper_title=row.paper_title,
            section_title=row.section_title,
            authors=row.authors,
            year=int(row.year),
            journal=row.journal,
            content=row.content,
            similarity=round(float(row.similarity), 4),
        )
        for row in ranked.itertuples(index=False)
    ]
    return corpus, hits
