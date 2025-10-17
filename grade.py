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

marks = []
for i in range(1, 6):
    mark = int(input(f"Enter mark for subject {i}: "))
    marks.append(mark)

average = sum(marks) / len(marks)
grade = get_grade(average)

print(f"Average mark: {average:.2f}")
print(f"Grade: {grade}")