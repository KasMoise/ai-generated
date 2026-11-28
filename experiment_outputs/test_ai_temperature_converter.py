import pytest

# ── Source code under test ──────────────────────────────────────────
def celsius_to_fahrenheit(c): return (c * 9/5) + 32
def fahrenheit_to_celsius(f): return (f - 32) * 5/9
def celsius_to_kelvin(c):
    if c < -273.15:
        raise ValueError("Temperature below absolute zero")
    return c + 273.15
def kelvin_to_celsius(k):
    if k < 0:
        raise ValueError("Kelvin cannot be negative")
    return k - 273.15

# ── Test cases ──────────────────────────────────────────────────────
def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212

def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100

def test_celsius_to_kelvin():
    assert celsius_to_kelvin(0) == 273.15
    assert celsius_to_kelvin(-273.15) == 0
    with pytest.raises(ValueError):
        celsius_to_kelvin(-273.16)

def test_kelvin_to_celsius():
    assert kelvin_to_celsius(273.15) == 0
    assert kelvin_to_celsius(0) == -273.15
    with pytest.raises(ValueError):
        kelvin_to_celsius(-1)
