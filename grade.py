def get_grade(marks):
    grades = {
        (90, 100): 'A',
        (80, 89): 'B',
        (70, 79): 'C',
        (60, 69): 'D',
        (50,59): 'E'
    }
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    elif marks >= 50:
        return 'E'
    return 'F'
marks = int(input("Enter marks: "))
grade = get_grade(marks)
print(f"The grade for {marks} marks is: {grade}")