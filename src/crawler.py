"""Crawler for quotes.toscrape.com.

The crawler follows the pagination links on the target website, extracts the
quote text from each page, and returns page-level documents for indexing.
"""

from __future__ import annotations

import time
from typing import Optional
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


POLITENESS_DELAY_SECONDS = 6


def fetch_page(url: str) -> Optional[str]:
    """Fetch a web page and return its HTML, or None if the request fails."""
    try:
        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "COMP3011-Search-Engine-Coursework/1.0"},
        )
        response.raise_for_status()
        return response.text
    except requests.RequestException as error:
        print(f"Error fetching {url}: {error}")
        return None


def parse_quotes(html: str, url: str) -> dict[str, str]:
    """Extract quote text from one HTML page.

    Returns a page document containing the page URL and all quote text on that
    page. The indexer later records word frequency and word positions within
    this combined page text.
    """
    soup = BeautifulSoup(html, "html.parser")
    quotes = []

    for quote in soup.select("div.quote"):
        text = quote.select_one("span.text")
        author = quote.select_one("small.author")
        parts = []
        if text:
            parts.append(text.get_text(" ", strip=True))
        if author:
            parts.append(author.get_text(" ", strip=True))
        if parts:
            quotes.append(" ".join(parts))

    return {"page_url": url, "text": " ".join(quotes)}


def find_next_page(html: str, base_url: str) -> Optional[str]:
    """Return the absolute URL of the next page, or None if there is no next link."""
    soup = BeautifulSoup(html, "html.parser")
    next_link = soup.select_one("li.next a")
    if not next_link or not next_link.get("href"):
        return None
    return urljoin(base_url, next_link["href"])


def crawl_site(base_url: str) -> list[dict[str, str]]:
    """Crawl all paginated quote pages from the target website.

    A delay of at least six seconds is applied between requests. The first page
    is fetched immediately; every later request waits before being sent.
    """
    pages = []
    current_url: Optional[str] = base_url
    first_request = True

    while current_url:
        if not first_request:
            time.sleep(POLITENESS_DELAY_SECONDS)
        first_request = False

        html = fetch_page(current_url)
        if html is None:
            break

        pages.append(parse_quotes(html, current_url))
        current_url = find_next_page(html, current_url)

    return pages
