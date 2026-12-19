# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 1
# Question Number: 1.3
# Immutable Student Gradebook Analytics

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


students = []
subject_names = ["Python", "Maths", "English", "Computer"]

n = int(input("Enter number of students: "))
for i in range(n):
    print(f"\nEnter details for student {i + 1}")
    roll_no = input("Roll number: ")
    name = input("Name: ")
    marks = []
    for subject in subject_names:
        mark = float(input(f"{subject} marks (out of 100): "))
        while mark < 0 or mark > 100:
            print("Marks must be between 0 and 100.")
            mark = float(input(f"{subject} marks (out of 100): "))
        marks.append(mark)

    # Store each student as a tuple inside the main tuple.
    students.append((roll_no, name, tuple(marks)))

students = tuple(students)

print("\n========== STUDENT GRADEBOOK ==========")
results = []
subject_totals = [0] * 4
passed_all = 0

for roll_no, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    grade = get_grade(percentage)
    results.append((name, total, percentage, grade))
    for i in range(4):
        subject_totals[i] += marks[i]
    if all(mark >= 40 for mark in marks):
        passed_all += 1
    print(f"{roll_no} | {name} | Total: {total:.1f}/400 | "
          f"Percentage: {percentage:.2f}% | Grade: {grade}")

if results:
    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    print("\nClass topper:", topper[0], f"({topper[2]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[2]:.2f}%)")
    print("\nSubject-wise averages:")
    for subject, total in zip(subject_names, subject_totals):
        print(f"{subject}: {total / len(students):.2f}")
    print("Students passing all subjects:", passed_all)
    ranked_names = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))
    print("Ranked student names:", ranked_names)
else:
    print("No student records entered.")
