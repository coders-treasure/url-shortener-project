import pytest
from app import generate_short_code

def test_short_code_length():
    """Tests that the generated code has the correct length."""
    print("Running test_short_code_length...")
    code_6 = generate_short_code(length=6)
    assert len(code_6) == 6

    code_10 = generate_short_code(length=10)
    assert len(code_10) == 10

def test_short_code_uniqueness():
    """Tests that two generated codes are (very likely) not the same."""
    print("Running test_short_code_uniqueness...")
    code1 = generate_short_code()
    code2 = generate_short_code()
    assert code1 != code2