import pytest

# ── Source code under test ──────────────────────────────────────────
def classify_grade(score):
    if not (0 <= score <= 100):
        raise ValueError("Score must be between 0 and 100")
    if score >= 90: return 'A'
    if score >= 80: return 'B'
    if score >= 70: return 'C'
    if score >= 60: return 'D'
    return 'F'

# ── Test cases ──────────────────────────────────────────────────────
def test_grade_A():           assert classify_grade(95) == 'A'
def test_grade_A_boundary():  assert classify_grade(90) == 'A'
def test_grade_B():           assert classify_grade(85) == 'B'
def test_grade_B_boundary():  assert classify_grade(80) == 'B'
def test_grade_C():           assert classify_grade(75) == 'C'
def test_grade_D():           assert classify_grade(65) == 'D'
def test_grade_F():           assert classify_grade(50) == 'F'
def test_grade_zero():        assert classify_grade(0) == 'F'
def test_grade_100():         assert classify_grade(100) == 'A'
def test_invalid_high():
    with pytest.raises(ValueError): classify_grade(110)
def test_invalid_negative():
    with pytest.raises(ValueError): classify_grade(-5)
