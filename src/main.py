"""Command line interface for the Search Engine Tool."""

from __future__ import annotations

from pathlib import Path

try:
    from crawler import crawl_site
    from indexer import build_index, load_index, save_index
    from search import find_pages, print_word_index
except ImportError:
    from .crawler import crawl_site
    from .indexer import build_index, load_index, save_index
    from .search import find_pages, print_word_index


BASE_URL = "https://quotes.toscrape.com/"
INDEX_FILE = Path(__file__).resolve().parent.parent / "data" / "index.json"


def print_menu() -> None:
    """Display available commands."""
    print("Search Engine Tool")
    print("Commands:")
    print("  build")
    print("  load")
    print("  print <word>")
    print("  find <query>")
    print("  exit")


def main() -> None:
    """Run the interactive command line application."""
    index = None
    print_menu()

    while True:
        command = input("> ").strip()
        if not command:
            print("Please enter a command.")
            continue

        action, _, argument = command.partition(" ")

        if action == "exit" and not argument:
            print("Goodbye.")
            break

        if action == "build" and not argument:
            print(f"Crawling {BASE_URL}. This may take about one minute.")
            pages = crawl_site(BASE_URL)
            if not pages:
                print("No pages were crawled. The index was not built.")
                continue
            index = build_index(pages)
            save_index(index, INDEX_FILE)
            print(f"Built index for {len(pages)} pages and saved it to {INDEX_FILE}.")
            continue

        if action == "load" and not argument:
            try:
                index = load_index(INDEX_FILE)
                print(f"Loaded index from {INDEX_FILE}.")
            except FileNotFoundError as error:
                print(error)
            continue

        if action == "print":
            if index is None:
                print("Please run 'build' or 'load' before searching.")
                continue
            if not argument:
                print("Please provide a word, for example: print love")
                continue
            print_word_index(index, argument)
            continue

        if action == "find":
            if index is None:
                print("Please run 'build' or 'load' before searching.")
                continue
            find_pages(index, argument)
            continue

        print("Unknown command. Use: build, load, print <word>, find <query>, exit.")


if __name__ == "__main__":
    main()
