"""Stage 3 of ingestion: split cleaned documents into retrieval-sized chunks.

A whole document is too big to hand to an embedding model or a
language model as one unit, and too coarse for retrieval - a question
about STEM OPT shouldn't pull back an entire multi-topic page. So we
split each document into overlapping chunks along paragraph
boundaries.

Chunk size is measured in characters, not tokens. The real embedding
model's tokenizer is not loaded until Milestone 3, so this is a
practical approximation (roughly 4 characters per English token, so
1000 characters is approximately 250 tokens) rather than an exact
token count. It will be revisited once the embedding model is wired
in.

Output: data/processed/chunks.jsonl, one JSON object per chunk - this
is Milestone 2's actual deliverable, the processed document corpus.
"""

import json
import logging
from pathlib import Path

from app.config import get_settings

logger = logging.getLogger(__name__)


def _tail_on_word_boundary(text: str, length: int) -> str:
    """Return the last `length` characters of text, trimmed so it starts
    at a word boundary instead of mid-word.

    A raw text[-length:] slice would as often as not cut a word in
    half (e.g. "rning program" instead of "learning program"). This
    finds the first space in the raw slice and starts after it.
    """
    if length <= 0:
        return ""

    tail = text[-length:]
    first_space = tail.find(" ")
    return tail[first_space + 1 :] if first_space != -1 else tail


def chunk_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    """Split paragraph-separated text into overlapping chunks.

    Paragraphs (separated by a blank line) are packed into a chunk
    until adding the next one would exceed chunk_size. The overlap
    carries the tail of one chunk into the start of the next, so a
    sentence that lands right on a chunk boundary is not stranded
    without context on either side.
    """
    paragraphs = [p for p in text.split("\n\n") if p]
    if not paragraphs:
        return []

    chunks: list[str] = []
    current = ""

    for paragraph in paragraphs:
        candidate = f"{current}\n\n{paragraph}" if current else paragraph

        if len(candidate) <= chunk_size or not current:
            current = candidate
            continue

        chunks.append(current)
        overlap_text = _tail_on_word_boundary(current, overlap)
        current = f"{overlap_text}\n\n{paragraph}" if overlap_text else paragraph

    if current:
        chunks.append(current)

    return chunks


def chunk_all() -> list[dict]:
    """Read data/processed/documents.jsonl and write data/processed/chunks.jsonl."""
    settings = get_settings()
    processed_dir: Path = settings.data_processed_dir
    documents_path = processed_dir / "documents.jsonl"

    all_chunks = []
    with documents_path.open(encoding="utf-8") as f:
        for line in f:
            document = json.loads(line)
            pieces = chunk_text(
                document["text"],
                chunk_size=settings.chunk_size_chars,
                overlap=settings.chunk_overlap_chars,
            )

            for index, piece in enumerate(pieces):
                all_chunks.append(
                    {
                        "chunk_id": f"{document['source_id']}-{index}",
                        "source_id": document["source_id"],
                        "chunk_index": index,
                        "title": document["title"],
                        "url": document["url"],
                        "source_name": document["source_name"],
                        "visa_category": document["visa_category"],
                        "text": piece,
                        "char_count": len(piece),
                    }
                )

            logger.info("Chunked %s -> %d chunks", document["source_id"], len(pieces))

    output_path = processed_dir / "chunks.jsonl"
    with output_path.open("w", encoding="utf-8") as f:
        for chunk in all_chunks:
            f.write(json.dumps(chunk) + "\n")

    return all_chunks


if __name__ == "__main__":
    logging.basicConfig(level="INFO")
    result_chunks = chunk_all()
    logger.info("Wrote %d total chunks", len(result_chunks))
