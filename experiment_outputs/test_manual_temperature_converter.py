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
def test_c_to_f_freezing():   assert celsius_to_fahrenheit(0) == 32
def test_c_to_f_boiling():    assert celsius_to_fahrenheit(100) == 212
def test_f_to_c_freezing():   assert fahrenheit_to_celsius(32) == 0
def test_f_to_c_boiling():    assert abs(fahrenheit_to_celsius(212) - 100) < 0.001
def test_c_to_k():            assert celsius_to_kelvin(0) == 273.15
def test_c_to_k_boundary():   assert abs(celsius_to_kelvin(-273.15)) < 0.001
def test_k_to_c():            assert abs(kelvin_to_celsius(273.15)) < 0.001
def test_below_absolute_zero():
    with pytest.raises(ValueError): celsius_to_kelvin(-300)
def test_negative_kelvin():
    with pytest.raises(ValueError): kelvin_to_celsius(-1)
def test_kelvin_near_zero():
    with pytest.raises(ValueError): kelvin_to_celsius(-0.001)
