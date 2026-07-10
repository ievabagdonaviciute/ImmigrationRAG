"""Run the full ingestion pipeline: download -> clean -> chunk.

This is the one command that takes the source list in sources.py all
the way to data/processed/chunks.jsonl, the corpus Milestone 3 will
embed into Chroma.

Usage:
    uv run python -m app.ingestion.run
"""

import logging

from app.ingestion.chunk import chunk_all
from app.ingestion.clean import clean_all
from app.ingestion.download import download_all

logger = logging.getLogger(__name__)


def run_pipeline() -> None:
    downloaded = download_all()
    logger.info("Stage 1 complete: downloaded %d sources", len(downloaded))

    documents = clean_all()
    logger.info("Stage 2 complete: cleaned %d documents", len(documents))

    chunks = chunk_all()
    logger.info("Stage 3 complete: produced %d chunks", len(chunks))


if __name__ == "__main__":
    logging.basicConfig(level="INFO")
    run_pipeline()
