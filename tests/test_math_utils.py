import pytest
from src.math_utils import add_numbers


def test_add_positive_numbers():
    """Test adding two positive numbers."""
    assert add_numbers(2, 3) == 5
    assert add_numbers(10, 20) == 30


def test_add_negative_numbers():
    """Test adding two negative numbers."""
    assert add_numbers(-5, -3) == -8
    assert add_numbers(-10, -20) == -30


def test_add_positive_and_negative():
    """Test adding a positive and negative number."""
    assert add_numbers(10, -5) == 5
    assert add_numbers(-10, 5) == -5


def test_add_with_zero():
    """Test adding with zero."""
    assert add_numbers(0, 5) == 5
    assert add_numbers(5, 0) == 5
    assert add_numbers(0, 0) == 0


def test_add_floats():
    """Test adding floating point numbers."""
    assert add_numbers(2.5, 3.5) == 6.0
    assert add_numbers(1.1, 2.2) == pytest.approx(3.3)
