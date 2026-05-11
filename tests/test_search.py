from src.search import find_pages, print_word_index


SAMPLE_INDEX = {
    "life": {
        "page1": {"frequency": 2, "positions": [1, 4]},
        "page2": {"frequency": 1, "positions": [3]},
    },
    "good": {
        "page1": {"frequency": 1, "positions": [2]},
        "page3": {"frequency": 1, "positions": [1]},
    },
    "friends": {
        "page1": {"frequency": 1, "positions": [3]},
        "page3": {"frequency": 2, "positions": [2, 5]},
    },
}


def test_print_word_index_existing_word(capsys):
    postings = print_word_index(SAMPLE_INDEX, "Life")

    output = capsys.readouterr().out
    assert "Index for 'life'" in output
    assert "page1" in output
    assert postings == SAMPLE_INDEX["life"]


def test_print_word_index_missing_word(capsys):
    postings = print_word_index(SAMPLE_INDEX, "unknown")

    output = capsys.readouterr().out
    assert "No index entry found" in output
    assert postings == {}


def test_find_pages_single_word_query(capsys):
    results = find_pages(SAMPLE_INDEX, "life")

    output = capsys.readouterr().out
    assert "Results for 'life'" in output
    assert [result["page_url"] for result in results] == ["page1", "page2"]


def test_find_pages_multi_word_query_requires_all_terms(capsys):
    results = find_pages(SAMPLE_INDEX, "good friends")

    output = capsys.readouterr().out
    assert "Results for 'good friends'" in output
    assert [result["page_url"] for result in results] == ["page3", "page1"]


def test_find_pages_empty_query(capsys):
    results = find_pages(SAMPLE_INDEX, "")

    output = capsys.readouterr().out
    assert "Please enter one or more search keywords" in output
    assert results == []


def test_find_pages_no_results(capsys):
    results = find_pages(SAMPLE_INDEX, "nonsense")

    output = capsys.readouterr().out
    assert "No results found" in output
    assert results == []


def test_find_pages_is_case_insensitive(capsys):
    results = find_pages(SAMPLE_INDEX, "GOOD FRIENDS")

    output = capsys.readouterr().out
    assert "Results for 'good friends'" in output
    assert len(results) == 2
