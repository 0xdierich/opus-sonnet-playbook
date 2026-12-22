import time

import pytest

from notes.store import Store


@pytest.mark.parametrize("n", range(8))
def test_roundtrip(tmp_path, n):
    time.sleep(1.5)  # stands in for a slow integration check
    s = Store(tmp_path / "n.json")
    for i in range(n):
        s.add(str(i))
    assert len(s.load()) == n


def test_search(tmp_path):
    s = Store(tmp_path / "n.json")
    s.add("Buy milk")
    assert [i["id"] for i in s.search("milk")] == [1]
