import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.app import dedupe, add

def test_dedupe():
    assert dedupe([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert dedupe([]) == []
    assert dedupe(["a", "a", "b"]) == ["a", "b"]

def test_add():
    assert add(2, 3) == 5
