"""Inverted index construction and JSON persistence."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


TOKEN_PATTERN = re.compile(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?")


def tokenize(text: str) -> list[str]:
    """Convert text into lowercase word tokens while ignoring punctuation."""
    return [match.group(0).lower() for match in TOKEN_PATTERN.finditer(text)]


def build_index(pages: list[dict[str, str]]) -> dict[str, dict[str, dict[str, Any]]]:
    """Build an inverted index from page documents.

    Format:
    {
        "word": {
            "page_url": {
                "frequency": 3,
                "positions": [1, 5, 9]
            }
        }
    }
    """
    index: dict[str, dict[str, dict[str, Any]]] = {}

    for page in pages:
        page_url = page["page_url"]
        tokens = tokenize(page.get("text", ""))

        for position, token in enumerate(tokens, start=1):
            postings = index.setdefault(token, {})
            page_entry = postings.setdefault(
                page_url,
                {"frequency": 0, "positions": []},
            )
            page_entry["frequency"] += 1
            page_entry["positions"].append(position)

    return index


def save_index(index: dict[str, Any], filepath: str | Path) -> None:
    """Save an inverted index as formatted JSON."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(index, file, indent=2, ensure_ascii=False)


def load_index(filepath: str | Path) -> dict[str, Any]:
    """Load an inverted index from JSON.

    Raises:
        FileNotFoundError: if the requested index file does not exist.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(
            f"Index file not found: {path}. Run 'build' first or check the path."
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)
