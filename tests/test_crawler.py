from unittest.mock import Mock, patch

import requests

from src.crawler import crawl_site, fetch_page, find_next_page, parse_quotes


HTML_PAGE_1 = """
<html>
  <body>
    <div class="quote">
      <span class="text">"The world as we have created it."</span>
      <small class="author">Albert Einstein</small>
    </div>
    <li class="next"><a href="/page/2/">Next</a></li>
  </body>
</html>
"""

HTML_PAGE_2 = """
<html>
  <body>
    <div class="quote">
      <span class="text">"It is our choices that show what we truly are."</span>
      <small class="author">J.K. Rowling</small>
    </div>
  </body>
</html>
"""


def test_fetch_page_success():
    response = Mock()
    response.text = "<html>ok</html>"
    response.raise_for_status.return_value = None

    with patch("src.crawler.requests.get", return_value=response):
        assert fetch_page("https://quotes.toscrape.com/") == "<html>ok</html>"


def test_fetch_page_network_error(capsys):
    with patch(
        "src.crawler.requests.get",
        side_effect=requests.RequestException("network down"),
    ):
        assert fetch_page("https://quotes.toscrape.com/") is None

    output = capsys.readouterr().out
    assert "Error fetching" in output


def test_parse_quotes_extracts_quote_text_and_author():
    page = parse_quotes(HTML_PAGE_1, "https://quotes.toscrape.com/")

    assert page["page_url"] == "https://quotes.toscrape.com/"
    assert "The world as we have created it" in page["text"]
    assert "Albert Einstein" in page["text"]


def test_find_next_page_returns_absolute_url():
    next_url = find_next_page(HTML_PAGE_1, "https://quotes.toscrape.com/")

    assert next_url == "https://quotes.toscrape.com/page/2/"


def test_find_next_page_returns_none_without_next_link():
    assert find_next_page(HTML_PAGE_2, "https://quotes.toscrape.com/page/2/") is None


def test_crawl_site_follows_pages_and_sleeps_between_requests():
    with patch("src.crawler.fetch_page", side_effect=[HTML_PAGE_1, HTML_PAGE_2]):
        with patch("src.crawler.time.sleep") as sleep_mock:
            pages = crawl_site("https://quotes.toscrape.com/")

    assert len(pages) == 2
    assert pages[0]["page_url"] == "https://quotes.toscrape.com/"
    assert pages[1]["page_url"] == "https://quotes.toscrape.com/page/2/"
    sleep_mock.assert_called_once_with(6)
