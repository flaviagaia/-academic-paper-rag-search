from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel, Field

from src.generation import build_grounded_academic_answer


BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Academic Paper RAG Search", version="0.1.0")


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=8)
    top_k: int = Field(default=3, ge=1, le=5)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/search")
def search(request: SearchRequest) -> dict:
    return build_grounded_academic_answer(BASE_DIR, query=request.query, top_k=request.top_k)
