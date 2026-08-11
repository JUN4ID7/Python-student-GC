# Student Grade Calculator

def calculate_grade(marks):
    total = sum(marks)
    percentage = total / len(marks)

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "Fail"

    return total, percentage, grade


marks = []

for i in range(5):
    mark = int(input(f"Enter marks of subject {i+1}: "))
    marks.append(mark)

total, percentage, grade = calculate_grade(marks)

print("----- Result -----")
print("Total marks:", total)
print("Percentage:", percentage)
print("Grade:", grade)