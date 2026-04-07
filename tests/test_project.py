from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from src.generation import build_grounded_academic_answer
from src.pipeline import run_pipeline


class AcademicPaperRagSearchTestCase(unittest.TestCase):
    def test_pipeline_contract(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            summary = run_pipeline(temp_dir)
            self.assertEqual(summary["dataset_source"], "academic_paper_local_sample")
            self.assertEqual(summary["document_count"], 8)
            self.assertGreaterEqual(summary["top_similarity"], 0.15)
            self.assertGreaterEqual(summary["confidence"], 0.25)

            report = json.loads(Path(summary["report_artifact"]).read_text(encoding="utf-8"))
            self.assertIn("answer", report)
            self.assertGreaterEqual(len(report["sources"]), 2)

    def test_query_returns_hallucination_related_paper(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            response = build_grounded_academic_answer(
                temp_dir,
                query="What helps reduce hallucinations in domain-specific RAG systems?",
                top_k=3,
            )
            self.assertEqual(response["sources"][0]["doc_id"], "PAPER-1007")
            self.assertIn("reduce hallucination risk", response["answer"])


if __name__ == "__main__":
    unittest.main()
