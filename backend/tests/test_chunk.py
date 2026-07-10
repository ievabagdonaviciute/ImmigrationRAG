from app.ingestion.chunk import chunk_text

PARAGRAPHS = [f"Paragraph {i}. " + ("word " * 20) for i in range(10)]
LONG_TEXT = "\n\n".join(PARAGRAPHS)


def test_single_short_text_returns_one_chunk():
    text = "One short paragraph."
    chunks = chunk_text(text, chunk_size=1000, overlap=100)

    assert chunks == [text]


def test_empty_text_returns_no_chunks():
    assert chunk_text("", chunk_size=1000, overlap=100) == []


def test_long_text_splits_into_multiple_chunks_within_size_limit():
    chunks = chunk_text(LONG_TEXT, chunk_size=300, overlap=50)

    assert len(chunks) > 1
    for chunk in chunks:
        assert len(chunk) <= 300 + 50  # allows for one paragraph pushing past the limit


def test_consecutive_chunks_share_overlapping_text():
    chunks = chunk_text(LONG_TEXT, chunk_size=300, overlap=50)

    first_chunk_tail = chunks[0][-50:]
    assert first_chunk_tail in chunks[1]


def test_no_paragraph_is_lost():
    chunks = chunk_text(LONG_TEXT, chunk_size=300, overlap=50)
    combined = "\n\n".join(chunks)

    for paragraph in PARAGRAPHS:
        assert paragraph in combined
