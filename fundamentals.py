"""Examples of Python fundamentals and descriptive statistics."""
from statistics import mean, median, multimode, variance, stdev
from pathlib import Path
import csv

# Variables, data types, and operators
student_name = "Dinesh"
age = 19
study_hours = 3.5
is_enrolled = True
print("Student:", student_name, "| age:", age, "| study hours:", study_hours)

# Conditional statements and loops
if study_hours >= 3:
    print("Study target reached")
else:
    print("Try to add more study time")

for day in range(1, 4):
    print(f"Practice day {day}")

# Function
def calculate_percentage(obtained, total):
    """Return a percentage, guarding against division by zero."""
    if total == 0:
        return 0
    return (obtained / total) * 100

print("Percentage:", calculate_percentage(42, 50))

# Lists, tuples, dictionaries, and sets
marks = [72, 88, 54, 81, 93]
student = ("S001", "Dinesh")
profile = {"name": "Dinesh", "course": "Data Science"}
unique_marks = set(marks)
print("Marks:", marks)
print("Student tuple:", student)
print("Profile:", profile)
print("Unique marks:", unique_marks)

# Basic file handling: read a CSV file
project_root = Path(__file__).resolve().parents[1]
csv_path = project_root / "data" / "student_performance.csv"
with csv_path.open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
print(f"Loaded {len(rows)} records from {csv_path.name}")

# Statistical foundations
print("Mean:", mean(marks))
print("Median:", median(marks))
print("Mode(s):", multimode(marks))
print("Variance:", round(variance(marks), 2))
print("Standard deviation:", round(stdev(marks), 2))
print("Sorted marks:", sorted(marks))
print("90th percentile (simple nearest-rank illustration):", sorted(marks)[-1])
