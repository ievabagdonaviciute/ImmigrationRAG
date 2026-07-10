"""Stage 1 of ingestion: download raw HTML for each configured source.

Each source is saved as two files under data/raw/<source_id>/:
  - page.html   the raw HTML exactly as the server returned it
  - meta.json    the URL, source name, HTTP status, and fetch time

Saving the raw HTML untouched (rather than only the cleaned text) means
if the cleaning logic in clean.py has a bug or needs improving later,
we can re-run cleaning without re-downloading anything.

USCIS's robots.txt specifies Crawl-delay: 10, so requests to
uscis.gov are spaced 10 seconds apart. This is a fixed, source-aware
delay rather than a single global one, since Study in the States and
the State Department do not require it.
"""

import json
import logging
import time
from datetime import UTC, datetime
from pathlib import Path

import httpx

from app.config import get_settings
from app.ingestion.sources import SOURCES, DocumentSource

logger = logging.getLogger(__name__)

USCIS_CRAWL_DELAY_DOMAIN = "uscis.gov"


def download_source(client: httpx.Client, source: DocumentSource, output_dir: Path) -> dict:
    """Fetch one source's HTML and write page.html + meta.json. Returns the metadata dict."""
    response = client.get(source.url, follow_redirects=True)

    source_dir = output_dir / source.source_id
    source_dir.mkdir(parents=True, exist_ok=True)

    (source_dir / "page.html").write_text(response.text, encoding="utf-8")

    metadata = {
        "source_id": source.source_id,
        "title": source.title,
        "url": source.url,
        "source_name": source.source_name,
        "visa_category": source.visa_category,
        "http_status": response.status_code,
        "fetched_at": datetime.now(UTC).isoformat(),
    }
    (source_dir / "meta.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    return metadata


def download_all(sources: list[DocumentSource] | None = None) -> list[dict]:
    """Download every configured source to disk, respecting USCIS's crawl delay."""
    settings = get_settings()
    sources = sources if sources is not None else SOURCES

    results = []
    with httpx.Client(
        headers={"User-Agent": settings.ingestion_user_agent},
        timeout=30.0,
    ) as client:
        for index, source in enumerate(sources):
            logger.info("Downloading %s (%s)", source.source_id, source.url)
            metadata = download_source(client, source, settings.data_raw_dir)
            results.append(metadata)

            is_last = index == len(sources) - 1
            if USCIS_CRAWL_DELAY_DOMAIN in source.url and not is_last:
                time.sleep(settings.uscis_crawl_delay_seconds)

    return results


if __name__ == "__main__":
    logging.basicConfig(level="INFO")
    downloaded = download_all()
    logger.info("Downloaded %d sources", len(downloaded))
