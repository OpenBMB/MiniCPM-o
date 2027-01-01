from pathlib import Path


def test_fallback_index_stays_in_range():
    source = Path(__file__).with_name("dataset.py").read_text()
    assert "random.randint(0, len(self) - 1)" in source
    assert "random.randint(0, len(self))" not in source
