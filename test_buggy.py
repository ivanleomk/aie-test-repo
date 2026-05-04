import pytest
from buggy import calculate_average, find_max, is_palindrome

def test_calculate_average():
    assert calculate_average([1, 2, 3, 4, 5]) == 3.0

def test_calculate_average_single_item():
    assert calculate_average([10]) == 10.0

def test_find_max_positive():
    assert find_max([1, 10, 5]) == 10

def test_find_max_negative():
    assert find_max([-10, -5, -3]) == -3

def test_is_palindrome_valid():
    assert is_palindrome("radar") is True

def test_is_palindrome_invalid():
    assert is_palindrome("river") is False
