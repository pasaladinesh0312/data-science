"""Load, clean, summarize, and visualize the sample dataset."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "student_performance.csv"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df["exam_date"] = pd.to_datetime(df["exam_date"], errors="coerce")

# Basic data inspection
print("\nFirst five rows:")
print(df.head())
print("\nData types:")
print(df.dtypes)
print("\nMissing values:")
print(df.isna().sum())

# Basic cleaning
df = df.drop_duplicates()
df["study_hours"] = pd.to_numeric(df["study_hours"], errors="coerce")
df["grade"] = pd.to_numeric(df["grade"], errors="coerce")
df["study_hours"] = df["study_hours"].fillna(df["study_hours"].median())
df["grade"] = df["grade"].fillna(df["grade"].median())

# Descriptive statistics and group analysis
print("\nDescriptive statistics:")
print(df[["age", "study_hours", "attendance_percent", "grade"]].describe())
print("\nAverage grade by category:")
print(df.groupby("category")["grade"].mean().round(2))

correlation = df["study_hours"].corr(df["grade"])
print("\nCorrelation between study hours and grade:", round(correlation, 3))

# Visualizations
plt.figure(figsize=(7, 4))
plt.hist(df["grade"], bins=5, edgecolor="black")
plt.title("Distribution of Student Grades")
plt.xlabel("Grade")
plt.ylabel("Number of students")
plt.tight_layout()
plt.savefig(REPORTS / "grade_distribution.png", dpi=150)
plt.close()

plt.figure(figsize=(7, 4))
plt.scatter(df["study_hours"], df["grade"])
plt.title("Study Hours vs Grade")
plt.xlabel("Study hours")
plt.ylabel("Grade")
plt.tight_layout()
plt.savefig(REPORTS / "study_hours_vs_grade.png", dpi=150)
plt.close()

print("\nCharts saved in the reports folder.")
