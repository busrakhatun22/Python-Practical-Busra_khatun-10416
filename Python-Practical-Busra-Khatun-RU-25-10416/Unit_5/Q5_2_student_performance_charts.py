# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 5
# Question Number: 5.2
# Multi-Chart Student Performance Report

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).parent

# Create a sample dataset of 20 students and 5 subjects.
students = [
    ("Asha", 88, 91, 84, 90, 86),
    ("Rahul", 72, 68, 75, 70, 74),
    ("Neha", 95, 93, 96, 92, 94),
    ("Aman", 61, 65, 58, 63, 60),
    ("Riya", 39, 45, 42, 38, 41),
    ("Kabir", 81, 79, 85, 83, 80),
    ("Sara", 55, 59, 62, 57, 60),
    ("Ishaan", 67, 70, 65, 69, 68),
    ("Maya", 91, 88, 94, 90, 92),
    ("Arjun", 44, 48, 46, 42, 45),
    ("Diya", 78, 82, 80, 76, 79),
    ("Dev", 85, 81, 87, 84, 86),
    ("Anaya", 93, 95, 91, 94, 96),
    ("Karan", 58, 61, 55, 60, 57),
    ("Meera", 74, 77, 72, 75, 73),
    ("Nikhil", 49, 52, 47, 50, 48),
    ("Tara", 89, 86, 90, 88, 91),
    ("Vivek", 63, 66, 61, 64, 65),
    ("Zoya", 97, 94, 98, 96, 95),
    ("Om", 32, 40, 35, 38, 36)
]
columns = ["Name", "Python", "Maths", "English", "DBMS", "Computer"]
df = pd.DataFrame(students, columns=columns)

subjects = columns[1:]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
def grade(percent):
    if percent >= 90:
        return "A"
    elif percent >= 75:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(folder / "student_marks.csv", index=False)

averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("========== STUDENT PERFORMANCE ==========")
print(df.to_string(index=False))
print("\nSubject averages:")
print(averages.round(2))
print("\nGrade distribution:")
print(grade_counts)

# 1. Bar chart: average marks per subject.
plt.figure(figsize=(8, 5))
bars = plt.bar(averages.index, averages.values, label="Average marks")
plt.bar_label(bars, fmt="%.1f", padding=3)
plt.title("Average Marks per Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(folder / "subject_average_bar.png", dpi=300)
plt.close()

# 2. Pie chart: percentage grade distribution.
plt.figure(figsize=(7, 6))
nonzero = grade_counts[grade_counts > 0]
explode = [0.10 if value == nonzero.max() else 0 for value in nonzero]
plt.pie(nonzero.values, labels=nonzero.index, autopct="%1.1f%%",
        startangle=90, explode=explode, shadow=True)
plt.title("Student Grade Distribution")
plt.legend(nonzero.index, title="Grades")
plt.tight_layout()
plt.savefig(folder / "grade_distribution_pie.png", dpi=300)
plt.close()

# 3. Histogram: overall percentage distribution.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(folder / "percentage_histogram.png", dpi=300)
plt.close()

print("\nSaved student_marks.csv and three chart PNG files.")
