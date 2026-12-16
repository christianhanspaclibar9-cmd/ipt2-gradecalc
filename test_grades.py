import pytest
from grades import compute_final_grade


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