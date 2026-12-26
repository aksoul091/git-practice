from student_analyzer import analyze_students
from student_analyzer import get_passed_students


def test_empty():
    result = analyze_students([])
    assert result == {
    "student_averages": {},
    "topper": None,
    "highest_average": None,
    "above_80": []
}

def test_students_without_marks():
    students = [
        {"name": "Rahul", "marks": {}},
        {"name": "Priya", "marks": {}}
    ]

    result = analyze_students(students)

    assert result == {'student_averages': {'Rahul': None, 'Priya': None}, 'topper': None, 'highest_average': None, 'above_80': []}

def test_normal_students():
    students = [
        {"name": "Rahul", "marks": {"math": 80, "python": 90}},
        {"name": "Priya", "marks": {"math": 95, "python": 85}},
        {"name": "Aman", "marks": {"math": 70, "python": 75}}
    ]

    result = analyze_students(students)

    assert result["student_averages"] == {
    "Rahul": 85.0,
    "Priya": 90.0,
    "Aman": 72.5}
    assert result["topper"] == "Priya"

    assert result["highest_average"] == 90.0

    assert result["above_80"] == ["Rahul", "Priya"]

from student_analyzer import analyze_students, get_passed_students


def test_empty_students():
    assert get_passed_students([]) == []


def test_one_passes_one_fails():
    students = [
        {"name": "Rahul", "marks": {"math": 40, "python": 50}},
        {"name": "Priya", "marks": {"math": 20, "python": 30}}
    ]

    assert get_passed_students(students) == ["Rahul"]


def test_all_students_fail():
    students = [
        {"name": "Rahul", "marks": {"math": 20, "python": 30}},
        {"name": "Priya", "marks": {"math": 10, "python": 25}}
    ]

    assert get_passed_students(students) == []


def test_empty_marks_ignored():
    students = [
        {"name": "Rahul", "marks": {}},
        {"name": "Priya", "marks": {"math": 60, "python": 80}}
    ]

    assert get_passed_students(students) == ["Priya"]


def test_average_exactly_40():
    students = [
        {"name": "Rahul", "marks": {"math": 30, "python": 50}}
    ]

    assert get_passed_students(students) == ["Rahul"]