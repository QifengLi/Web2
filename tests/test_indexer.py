from src.indexer import build_index, load_index, save_index, tokenize


def test_tokenize_lowercases_words():
    assert tokenize("Life LOVE Life") == ["life", "love", "life"]


def test_tokenize_handles_punctuation():
    assert tokenize('"Hello, world!" It is good.') == ["hello", "world", "it", "is", "good"]


def test_build_index_counts_frequency():
    pages = [{"page_url": "page1", "text": "good good life"}]

    index = build_index(pages)

    assert index["good"]["page1"]["frequency"] == 2
    assert index["life"]["page1"]["frequency"] == 1


def test_build_index_records_positions():
    pages = [{"page_url": "page1", "text": "good friends are good"}]

    index = build_index(pages)

    assert index["good"]["page1"]["positions"] == [1, 4]
    assert index["friends"]["page1"]["positions"] == [2]


def test_save_and_load_index(tmp_path):
    index = {"life": {"page1": {"frequency": 1, "positions": [1]}}}
    filepath = tmp_path / "index.json"

    save_index(index, filepath)
    loaded = load_index(filepath)

    assert loaded == index


def test_load_index_missing_file_has_clear_error(tmp_path):
    filepath = tmp_path / "missing.json"

    try:
        load_index(filepath)
    except FileNotFoundError as error:
        assert "Index file not found" in str(error)
    else:
        raise AssertionError("Expected FileNotFoundError")
