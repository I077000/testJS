"""Unit tests for the say_hello tool."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from tools import say_hello


def test_say_hello_returns_greeting():
    """say_hello tool must return 'Hello Shrijan'."""
    result = say_hello.invoke({})
    assert result == "Hello Shrijan"


def test_say_hello_contains_shrijan():
    """say_hello greeting must mention Shrijan."""
    result = say_hello.invoke({})
    assert "Shrijan" in result


def test_say_hello_contains_hello():
    """say_hello greeting must contain Hello."""
    result = say_hello.invoke({})
    assert "Hello" in result
