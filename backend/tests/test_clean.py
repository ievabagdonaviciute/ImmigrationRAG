from app.ingestion.clean import clean_html_to_text

SAMPLE_HTML = """
<html>
  <head><style>.hidden { display: none; }</style></head>
  <body>
    <nav>Home | About | Contact</nav>
    <header>Site Header</header>
    <main>
      <h1>Optional Practical Training</h1>
      <p>OPT is temporary employment  directly related to
         an F-1 student's major area of study.</p>
      <ul>
        <li>Pre-completion OPT</li>
        <li>Post-completion OPT</li>
      </ul>
    </main>
    <footer>Copyright 2026</footer>
    <script>console.log("tracking");</script>
  </body>
</html>
"""


def test_strips_navigation_header_and_footer():
    text = clean_html_to_text(SAMPLE_HTML)

    assert "Home | About | Contact" not in text
    assert "Site Header" not in text
    assert "Copyright 2026" not in text
    assert "tracking" not in text


def test_keeps_heading_and_paragraph_text():
    text = clean_html_to_text(SAMPLE_HTML)

    assert "Optional Practical Training" in text
    assert "OPT is temporary employment directly related" in text


def test_keeps_list_items_as_separate_paragraphs():
    text = clean_html_to_text(SAMPLE_HTML)

    assert "Pre-completion OPT" in text
    assert "Post-completion OPT" in text


def test_collapses_internal_whitespace():
    text = clean_html_to_text(SAMPLE_HTML)

    assert "employment  directly" not in text
    assert "employment directly" in text
