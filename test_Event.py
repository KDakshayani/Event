from Event import calculate_fee

def test_student_fee():
    assert calculate_fee("student", 2) == 1000

def test_faculty_fee():
    assert calculate_fee("faculty", 2) == 2000

def test_industry_fee():
    assert calculate_fee("industry", 2) == 3000

def test_single_student():
    assert calculate_fee("student", 1) == 500

def test_invalid_category():
    assert calculate_fee("invalid", 2) == 0
