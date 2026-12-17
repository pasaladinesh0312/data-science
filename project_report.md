# Data Science Fundamentals Assessment
**Student Name:** Pasala Dinesh

## 1. Introduction
This project demonstrates foundational data science concepts through a small fictional student-performance dataset. It covers the data science lifecycle, Python programming, statistical foundations, data types, data cleaning, and basic visualization.

## 2. Objectives
- Understand data collection, cleaning, exploration, analysis, and reporting.
- Practice Python variables, operators, conditions, loops, functions, collections, and file handling.
- Calculate descriptive statistics and correlation.
- Identify numerical, categorical, datetime, and text fields.
- Follow readable, documented, and reproducible coding practices.

## 3. Dataset
`student_performance.csv` contains fictional records with age, study hours, attendance percentage, category, grade, exam date, and short feedback. The dataset is intended only for practice.

## 4. Methodology
The analysis loads the CSV with Pandas, inspects rows and data types, checks missing values, removes duplicate rows, converts dates and numeric columns, and fills missing numeric values with their medians. It then calculates descriptive statistics, compares average grades by category, calculates the correlation between study hours and grades, and creates a histogram and scatter plot.

## 5. Data types
- Numerical: age, study hours, attendance percentage, grade.
- Categorical: category.
- Datetime: exam date.
- Text: feedback and student ID.

## 6. Statistical concepts
The fundamentals script demonstrates mean, median, mode, sample variance, and sample standard deviation. The analysis script uses correlation to describe the strength and direction of a linear relationship. Correlation does not establish causation.

## 7. Findings
Run `python src/analyze_data.py` to generate the exact summary statistics and charts from the included dataset. The sample is small and fictional, so findings are demonstrations of analytical methods rather than evidence about a real population.

## 8. Best practices
The code uses descriptive names, functions, comments, pathlib for file paths, explicit date conversion, duplicate checks, and repeatable scripts. Results should be interpreted with attention to dataset size, quality, and limitations.

## 9. Conclusion
The project provides practical experience with Python and the basic stages of data analysis. It forms a foundation for more advanced work in exploratory data analysis, machine learning, and responsible data-driven decision-making.
