import pytest

# ── Source code under test ──────────────────────────────────────────
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero")
    return a / b

# ── Test cases ──────────────────────────────────────────────────────
def test_add():               assert add(200, 300) == 500
def test_add_negative():      assert add(-100, -200) == -300
def test_add_zero():          assert add(0, 0) == 0
def test_subtract():          assert subtract(100, 40) == 60
def test_subtract_negative(): assert subtract(30, 70) == -40
def test_multiply():          assert multiply(30, 40) == 1200
def test_multiply_zero():     assert multiply(50, 0) == 0
def test_divide():            assert divide(100, 20) == 5.0
def test_divide_float():      assert abs(divide(1, 3) - 0.333) < 0.001
def test_divide_by_zero():
    with pytest.raises(ValueError): divide(5, 0)
