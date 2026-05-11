"""Search and display functions for the inverted index."""

from __future__ import annotations

from typing import Any

try:
    from indexer import tokenize
except ImportError:
    from .indexer import tokenize


def print_word_index(index: dict[str, Any], word: str) -> dict[str, Any]:
    """Print the inverted index postings for a single word."""
    tokens = tokenize(word)
    if not tokens:
        print("Please provide a word to print.")
        return {}

    normalized_word = tokens[0]
    postings = index.get(normalized_word)
    if not postings:
        print(f"No index entry found for '{normalized_word}'.")
        return {}

    print(f"Index for '{normalized_word}':")
    for page_url in sorted(postings):
        entry = postings[page_url]
        print(f"- {page_url}")
        print(f"  frequency: {entry['frequency']}")
        print(f"  positions: {entry['positions']}")

    return postings


def find_pages(index: dict[str, Any], query: str) -> list[dict[str, Any]]:
    """Find pages containing all query terms and print ranked results."""
    query_terms = tokenize(query)
    if not query_terms:
        print("Please enter one or more search keywords.")
        return []

    unique_terms = list(dict.fromkeys(query_terms))
    missing_terms = [term for term in unique_terms if term not in index]
    if missing_terms:
        print(f"No results found for: {' '.join(unique_terms)}")
        return []

    matching_urls = set(index[unique_terms[0]].keys())
    for term in unique_terms[1:]:
        matching_urls &= set(index[term].keys())

    if not matching_urls:
        print(f"No results found for: {' '.join(unique_terms)}")
        return []

    results = []
    for page_url in matching_urls:
        matches = {
            term: {
                "frequency": index[term][page_url]["frequency"],
                "positions": index[term][page_url]["positions"],
            }
            for term in unique_terms
        }
        score = sum(match["frequency"] for match in matches.values())
        results.append({"page_url": page_url, "score": score, "matches": matches})

    results.sort(key=lambda result: (-result["score"], result["page_url"]))

    print(f"Results for '{' '.join(unique_terms)}':")
    for result in results:
        print(f"- {result['page_url']} (score: {result['score']})")
        for term, match in result["matches"].items():
            print(
                f"  {term}: frequency {match['frequency']}, "
                f"positions {match['positions']}"
            )

    return results
