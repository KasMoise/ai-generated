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
def test_add_normal():
    assert add(2, 3) == 5

def test_add_boundary_values():
    assert add(-1, 1) == 0

def test_add_edge_case():
    assert add(0, 0) == 0

def test_subtract_normal():
    assert subtract(5, 3) == 2

def test_subtract_boundary_values():
    assert subtract(-1, -1) == 0

def test_subtract_edge_case():
    assert subtract(0, 0) == 0

def test_multiply_normal():
    assert multiply(4, 3) == 12

def test_multiply_boundary_values():
    assert multiply(-2, -3) == 6

def test_multiply_edge_case():
    assert multiply(0, 5) == 0

def test_divide_normal():
    assert divide(10, 2) == 5.0

def test_divide_boundary_values():
    assert divide(-4, -2) == 2.0

def test_divide_edge_case():
    assert divide(0, 1) == 0.0

def test_divide_exception():
    with pytest.raises(ValueError):
        divide(5, 0)
