# Search Engine Tool

## Project Overview

This project is a Python command line search engine for
<https://quotes.toscrape.com/>. It crawls all paginated quote pages, builds an
inverted index, saves the index as JSON, and lets users search from an
interactive terminal.

## Features

- Crawls all pages from `quotes.toscrape.com`
- Follows the website's `next` pagination links automatically
- Uses a minimum six-second politeness delay between requests
- Builds a case-insensitive inverted index
- Stores `page_url`, `frequency`, and `positions` for each word
- Saves and loads the index from `data/index.json`
- Supports `build`, `load`, `print <word>`, `find <query>`, and `exit`
- Supports single-word and multi-word search
- Includes pytest tests for crawler, indexer, and search logic

## Repository Structure

```text
Web2/
├── src/
│   ├── __init__.py
│   ├── crawler.py
│   ├── indexer.py
│   ├── search.py
│   └── main.py
├── tests/
│   ├── test_crawler.py
│   ├── test_indexer.py
│   └── test_search.py
├── data/
│   └── index.json
├── requirements.txt
└── README.md
```

`data/index.json` is created by running the `build` command.

## Installation

```bash
git clone https://github.com/QifengLi/Web2.git
cd Web2
pip install -r requirements.txt
```

## Usage

Start the command line program:

```bash
python src/main.py
```

The program displays:

```text
Search Engine Tool
Commands:
  build
  load
  print <word>
  find <query>
  exit
```

## Command Examples

Build the index by crawling the website:

```text
build
```

Load an existing index:

```text
load
```

Print the inverted index entry for one word:

```text
print love
```

Search for one word:

```text
find life
```

Search for pages that contain all query words:

```text
find good friends
```

Exit the program:

```text
exit
```

## Testing Instructions

Run the test suite:

```bash
pytest
```

Run tests with coverage:

```bash
coverage run -m pytest
coverage report
```

The crawler tests mock network requests and `time.sleep`, so the tests do not
depend on the live website and do not wait six seconds.

## Inverted Index Design

The index is stored as a nested dictionary:

```json
{
  "word": {
    "page_url": {
      "frequency": 3,
      "positions": [1, 5, 9]
    }
  }
}
```

The outer key is a lowercase word. The next key is the page URL where the word
appears. Each page entry stores the word frequency on that page and the word
positions in the page text. A dictionary is used because it gives direct lookup
for words and page URLs, which is suitable for a small command line search
engine.

## Politeness Window Explanation

The crawler uses `POLITENESS_DELAY_SECONDS = 6` in `src/crawler.py`. The first
page is requested immediately, then `time.sleep(6)` is called before each later
request. This means there is at least a six-second delay between consecutive
requests to the target website.

## GenAI Usage Declaration

I used GenAI as a programming support tool during this coursework. It helped me
plan the project structure, understand how to combine `requests` and
BeautifulSoup for crawling, design the inverted index, and create initial pytest
ideas. However, I did not treat the generated output as automatically correct.
Some AI suggestions were too generic, missed edge cases, or did not clearly
enforce the six-second politeness window. I reviewed the code manually, checked
that every required command was implemented, added tests for errors and empty
queries, mocked network requests and `time.sleep`, and ran the test suite. GenAI
improved my efficiency, but the final design decisions, validation, debugging,
and understanding of the submitted code are my responsibility.

## Limitations

- The search engine indexes pages from one website only.
- Ranking is simple and based on total matched word frequency.
- It does not implement phrase search, stemming, spelling correction, or TF-IDF.
- The index stores page-level results, not individual quote-level results.

## Future Improvements

- Add phrase search for exact multi-word matches.
- Add TF-IDF scoring for better ranking.
- Store quote text snippets with each result.
- Add command line arguments for non-interactive use.
- Add logging instead of simple terminal messages.
