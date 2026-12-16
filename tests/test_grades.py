import pytest
from app.grades import average, gpa, grade_report, is_pass, letter_grade
from app.grades import average, gpa, is_pass, letter_grade
from app.grades import average, gpa, letter_grade


@pytest.mark.parametrize("marks, expected", [
    (100, "A"), (85, "A"), (84.9, "B"), (70, "B"),
    (60, "C"), (50, "D"), (49, "F"), (0, "F"),
])
def test_letter_grade_boundaries(marks, expected):
    assert letter_grade(marks) == expected


@pytest.mark.parametrize("bad", [-1, 101])
def test_letter_grade_rejects_out_of_range(bad):
    with pytest.raises(ValueError):
        letter_grade(bad)


def test_average():
    assert average([80, 90, 70]) == 80.0


def test_average_empty_list():
    with pytest.raises(ValueError):
        average([])


def test_gpa_weighted_by_credit_hours():
    # A (4.0) x 3 credits + C (2.0) x 1 credit = 14 / 4 = 3.5
    assert gpa([(90, 3), (65, 1)]) == 3.5


def test_gpa_zero_credits():
    with pytest.raises(ValueError):
        gpa([])





@pytest.mark.parametrize("marks, expected", [
    (49.9, False), (50, True), (100, True), (0, False),
])
def test_is_pass_boundaries(marks, expected):
    assert is_pass(marks) is expected


@pytest.mark.parametrize("bad", [-1, 100.1, 101])
def test_is_pass_rejects_out_of_range(bad):
    with pytest.raises(ValueError):
        is_pass(bad)



        

def test_grade_report():
    r = grade_report([90, 40, 60])
    assert r["count"] == 3
    assert r["highest"] == 90
    assert r["lowest"] == 40
    assert r["average"] == 63.33
    assert r["passed"] == 2
    assert r["failed"] == 1


    

def test_gpa_uses_grade_b_points():
    # B (3.0) x 2 + A (4.0) x 2 = 14 / 4 = 3.5
    assert gpa([(75, 2), (90, 2)]) == 3.5


def test_gpa_rounds_to_two_decimals():
    # A + C + D = 7 points / 3 courses = 2.3333...
    assert gpa([(90, 1), (65, 1), (55, 1)]) == 2.33