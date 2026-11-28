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
def test_classify_grade_normal():
    assert classify_grade(95) == 'A'
    assert classify_grade(85) == 'B'
    assert classify_grade(75) == 'C'
    assert classify_grade(65) == 'D'
    assert classify_grade(55) == 'F'

def test_classify_grade_boundary_values():
    assert classify_grade(100) == 'A'
    assert classify_grade(0) == 'F'

def test_classify_grade_edge_cases():
    assert classify_grade(90) == 'A'
    assert classify_grade(80) == 'B'
    assert classify_grade(70) == 'C'
    assert classify_grade(60) == 'D'

def test_classify_grade_exception():
    with pytest.raises(ValueError):
        classify_grade(105)
    with pytest.raises(ValueError):
        classify_grade(-5)
