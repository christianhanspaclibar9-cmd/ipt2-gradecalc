import pytest
from grades import compute_final_grade, remark


# Normal values (expected results worked out by hand)
@pytest.mark.parametrize(
    "prelim, midterm, finals, expected",
    [
        (80, 80, 80, 80.0),    # 24 + 24 + 32
        (70, 80, 90, 81.0),    # 21 + 24 + 36
        (90, 85, 95, 90.5),    # 27 + 25.5 + 38
        (60, 70, 65, 65.0),    # 18 + 21 + 26
        (85, 90, 100, 92.5),   # 25.5 + 27 + 40
    ],
)
def test_compute_final_grade_normal(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected, abs=0.01)


# Zero and 100
def test_all_zero():
    assert compute_final_grade(0, 0, 0) == 0


def test_all_hundred():
    assert compute_final_grade(100, 100, 100) == 100


def test_result_is_rounded_to_two_decimals():
    # 77*0.3 + 83*0.3 + 79*0.4 = 23.1 + 24.9 + 31.6
    assert compute_final_grade(77, 83, 79) == pytest.approx(79.6, abs=0.01)


# Boundaries of remark()
@pytest.mark.parametrize(
    "grade, expected",
    [
        (74.99, "FAILED"),
        (75, "PASSED"),
        (75.01, "PASSED"),
        (0, "FAILED"),
        (100, "PASSED"),
    ],
)
def test_remark_boundaries(grade, expected):
    assert remark(grade) == expected


# Invalid scores: below 0 or above 100 in each field
@pytest.mark.parametrize(
    "prelim, midterm, finals",
    [
        (-1, 80, 80),
        (80, -1, 80),
        (80, 80, -1),
        (101, 80, 80),
        (80, 101, 80),
        (80, 80, 101),
    ],
)
def test_invalid_scores_raise_value_error(prelim, midterm, finals):
    with pytest.raises(ValueError):
        compute_final_grade(prelim, midterm, finals)