from student import Student

def test_grade_S():
    s = Student("A", "CSE", "6", [95, 92, 90])
    assert s.assign_grade() == "S"

def test_grade_A():
    s = Student("B", "ECE", "5", [85, 82, 88])
    assert s.assign_grade() == "A"

def test_grade_B():
    s = Student("C", "ME", "4", [70, 75, 72])
    assert s.assign_grade() == "B"

def test_grade_C():
    s = Student("D", "IT", "3", [55, 58, 60])
    assert s.assign_grade() == "C"

def test_grade_D():
    s = Student("E", "CE", "2", [45, 42, 48])
    assert s.assign_grade() == "D"

def test_grade_F():
    s = Student("F", "EEE", "1", [30, 35, 38])
    assert s.assign_grade() == "F"
