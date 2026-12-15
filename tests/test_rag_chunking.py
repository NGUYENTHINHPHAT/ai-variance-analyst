"""Tests for how company documents are split before they are indexed."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from rag_pipeline import CHUNK_SIZE, chunk_document, load_rag_documents  # noqa: E402


def test_each_section_becomes_one_chunk_with_its_heading():
    text = "# Title\nIntro\n\n---\n\n## Empty parent\n\n### A\nfirst\n\n### B\nsecond\n"
    assert [c["text"] for c in chunk_document(text, "doc")] == ["# Title\nIntro", "### A\nfirst", "### B\nsecond"]


def test_long_section_is_split_and_every_piece_keeps_the_heading():
    body = " ".join(f"word{i}" for i in range(400))
    chunks = chunk_document(f"## Long\n{body}", "doc")
    assert len(chunks) > 1
    assert all(c["text"].startswith("## Long\n") for c in chunks)
    assert all(len(c["text"]) <= CHUNK_SIZE + len("## Long\n") for c in chunks)
    assert len({c["chunk_id"] for c in chunks}) == len(chunks)
    assert chunks[-1]["text"].endswith("word399")


def test_approval_entries_stay_whole():
    """The budget, the approved amount and the approver must be retrieved together."""
    texts = [c["text"] for c in load_rag_documents(os.path.join(ROOT, "rag_docs"))]
    assert any(all(s in t for s in ("$9,240", "$5,000", "CFO", "March 2024")) for t in texts)
    assert any(all(s in t for s in ("$239,400", "$90,000", "$40,000", "CEO and CFO", "June 2024")) for t in texts)
