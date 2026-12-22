import numpy as np
import pandas as pd
import os

print("----- NUMPY OPERATIONS -----")

marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 88, 95],
    [70, 80, 75]
])
print("----------------------------------")
print("Marks Array:")
print(marks)
print("----------------------------------")
print("Shape:", marks.shape)
student_avg = np.mean(marks, axis=1)
print("Student averages:", student_avg)
print("----------------------------------")
subject_avg = np.mean(marks, axis=0)
print("Subject averages:", subject_avg)
print("----------------------------------")
grace_marks = marks + 5
print("Marks after adding grace marks:")
print(grace_marks)
print("----------------------------------")
weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks, weights)

print("Weighted scores:", weighted_scores)

print("------------------------------------------------")

print("\n----- PANDAS OPERATIONS -----")

employees = pd.read_csv("week1-assessment/data/employees.csv")

print("\nEmployee Information:")
employees.info()
print("----------------------------------")
print("\nStatistical Description:")
print(employees.describe())
print("----------------------------------")
print("\nUsing loc:")
print(employees.loc[0:2, ["name", "department", "salary"]])
print("----------------------------------")
# ILOC example
print("\nUsing iloc:")
print(employees.iloc[0:3, 0:4])
print("----------------------------------")
print("\nEmployees with salary greater than 50000:")
print(employees[employees["salary"] > 50000])
print("----------------------------------")

print("\n----- DATA CLEANING -----")

print("Missing salaries:")
print(employees["salary"].isnull().sum())
print("----------------------------------")
employees = employees.drop_duplicates()
employees["salary"] = pd.to_numeric(
    employees["salary"], errors="coerce"
)

median_salary = employees["salary"].median()

employees["salary"] = employees["salary"].fillna(
    median_salary
)

employees["id"] = employees["id"].astype(int)
employees["salary"] = employees["salary"].astype(float)

print("\nCleaned Employee Data:")
print(employees)

print("\nMedian Salary:", median_salary)

print("Remaining Missing Values:")
print(employees.isnull().sum())

print("----------------------------------")
print("\n----- DEPARTMENT SUMMARY -----")
print("----------------------------------")
department_summary = employees.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

print(department_summary)
print("-------------------------")
print("\nHeadcount:")

for index, row in department_summary.iterrows():
    print(row["department"], int(row["headcount"]))

print("----------------------------------")

print("\n----- MERGE OPERATIONS -----")

departments = pd.read_csv("week1-assessment/data/departments.csv")

departments = departments.drop_duplicates()

departments["budget"] = pd.to_numeric(
    departments["budget"], errors="coerce"
)

# INNER JOIN
inner_result = pd.merge(
    employees,
    departments,
    on="department",
    how="inner"
)

print("\nINNER JOIN:")
print(inner_result)

print("--===================================")
# LEFT JOIN
left_result = pd.merge(
    employees,
    departments,
    on="department",
    how="left"
)

print("\nLEFT JOIN:")
print(left_result)

print("=========================================")

# OUTER JOIN
outer_result = pd.merge(
    department_summary,
    departments,
    on="department",
    how="outer"
)

print("\nOUTER JOIN:")
print(outer_result)

# Department with no employees
no_employees = outer_result[
    outer_result["headcount"].isna()
]
print("----------------------------------")
print("\nDepartments with no employees:")
print(no_employees["department"].tolist())

print("=============================================")

os.makedirs("charts", exist_ok=True)
import matplotlib.pyplot as plt
# Chart 1: BAR CHART
plt.figure(figsize=(8, 5))

plt.bar(
    department_summary["department"],
    department_summary["headcount"],
    label="Employee Count"
)

plt.title("Employee Headcount by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.legend()

plt.savefig("charts/department_headcount.png")
plt.show()


# Chart 2: HISTOGRAM
plt.figure(figsize=(8, 5))

plt.hist(
    employees["salary"],
    bins=5,
    label="Salary Distribution"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()

plt.savefig("charts/salary_histogram.png")
plt.show()


# Chart 3: SCATTER PLOT
plt.figure(figsize=(8, 5))

plt.scatter(
    employees["id"],
    employees["salary"],
    label="Employee Salary"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.savefig("charts/salary_scatter.png")
plt.show()



# Chart 4: LINE CHART
plt.figure(figsize=(8, 5))

plt.plot(
    department_summary["department"],
    department_summary["average_salary"],
    marker="o",
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()

plt.savefig("charts/department_salary_line.png")
plt.show()

print("\nAll four charts saved successfully!")

print("-------------------------------------------")