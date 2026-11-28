from lingua_textrank import rank_sentences, split_sentences, summarize


def test_split_sentences():
    assert split_sentences("One. Two! Three?") == ["One.", "Two!", "Three?"]


def test_short_text_is_returned_unchanged():
    text = "Only one sentence here."
    assert rank_sentences(text, top_k=3) == [text]


def test_summary_keeps_key_sentence():
    text = ("Cats are independent animals. Cats need little attention. "
            "The weather in Paris is mild today.")
    summary = summarize(text, top_k=1)
    assert "Cats" in summary


def test_empty_input():
    assert summarize("") == ""
    assert rank_sentences("Hello", top_k=0) == []
