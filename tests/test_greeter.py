import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from helloworld.core.greeter import Greeter


def test_greet_default():
    """Test default greeting."""
    greeter = Greeter()
    assert greeter.greet() == "Hello, World!"


def test_greet_with_name():
    """Test greeting with custom name."""
    greeter = Greeter("Alice")
    assert greeter.greet() == "Hello, Alice!"


def test_greet_multiple():
    """Test greeting multiple people."""
    greeter = Greeter()
    result = greeter.greet_multiple(["Alice", "Bob", "Charlie"])
    assert result == "Hello, Alice, Bob, and Charlie!"


def test_greet_empty_list():
    """Test greeting empty list."""
    greeter = Greeter()
    result = greeter.greet_multiple([])
    assert result == "Hello, everyone!"
