# grade_evaluation.py

def get_grade(mark):
    if mark >= 90:
        return 'A'
    elif mark >= 75:
        return 'B'
    elif mark >= 60:
        return 'C'
    elif mark >= 40:
        return 'D'
    else:
        return 'Fail'

mark = int(input("Enter the student's mark: "))
grade = get_grade(mark)
print(f"The student's grade is: {grade}")