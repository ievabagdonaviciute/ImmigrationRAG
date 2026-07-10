"""Stage 2 of ingestion: turn raw HTML into clean, readable plain text.

Government pages are full of content we never want in the corpus:
navigation menus, cookie banners, footers, script tags. This module
strips all of that out and keeps only the actual article text, one
paragraph per line, so chunk.py has clean input to split.

Output: data/processed/documents.jsonl, one JSON object per source,
each holding the full cleaned text plus its source metadata.
"""

import json
import logging
import re
from pathlib import Path

from bs4 import BeautifulSoup

from app.config import get_settings

logger = logging.getLogger(__name__)

# Tags that never contain article content, regardless of which site
# we are looking at.
TAGS_TO_STRIP = ["script", "style", "nav", "header", "footer", "aside", "form", "noscript"]

# Elements whose text we treat as one paragraph each. Headings are
# included so section titles stay attached to the text that follows
# them once chunked.
CONTENT_TAGS = ["h1", "h2", "h3", "h4", "h5", "h6", "p", "li"]


def extract_main_content(html: str) -> BeautifulSoup:
    """Return the soup narrowed down to the page's main content area."""
    soup = BeautifulSoup(html, "lxml")

    for tag_name in TAGS_TO_STRIP:
        for tag in soup.find_all(tag_name):
            tag.decompose()

    main = soup.find("main") or soup.find(attrs={"role": "main"}) or soup.find("article")
    return main if main is not None else soup


def clean_html_to_text(html: str) -> str:
    """Convert raw HTML into paragraph-separated plain text."""
    content = extract_main_content(html)

    paragraphs = []
    for tag in content.find_all(CONTENT_TAGS):
        text = tag.get_text(separator=" ", strip=True)
        text = re.sub(r"\s+", " ", text)
        if text:
            paragraphs.append(text)

    return "\n\n".join(paragraphs)


def clean_all() -> list[dict]:
    """Read every downloaded source from data/raw/ and write cleaned text
    plus metadata to data/processed/documents.jsonl.
    """
    settings = get_settings()
    raw_dir: Path = settings.data_raw_dir
    processed_dir: Path = settings.data_processed_dir
    processed_dir.mkdir(parents=True, exist_ok=True)

    documents = []
    for source_dir in sorted(raw_dir.iterdir()):
        html_path = source_dir / "page.html"
        meta_path = source_dir / "meta.json"
        if not html_path.exists() or not meta_path.exists():
            continue

        metadata = json.loads(meta_path.read_text(encoding="utf-8"))
        cleaned_text = clean_html_to_text(html_path.read_text(encoding="utf-8"))

        document = {**metadata, "text": cleaned_text, "char_count": len(cleaned_text)}
        documents.append(document)
        logger.info("Cleaned %s -> %d characters", metadata["source_id"], len(cleaned_text))

    output_path = processed_dir / "documents.jsonl"
    with output_path.open("w", encoding="utf-8") as f:
        for document in documents:
            f.write(json.dumps(document) + "\n")

    return documents


if __name__ == "__main__":
    logging.basicConfig(level="INFO")
    cleaned = clean_all()
    logger.info("Cleaned %d documents", len(cleaned))
