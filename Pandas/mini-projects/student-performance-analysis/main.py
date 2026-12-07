import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

data = pd.read_csv("dataset.csv")

# Display the first five rows of the dataset
print("First few rows of the dataset:")
print(data.head())

#Display the last five rows of the dataset
print("\nLast few rows of the dataset:")
print(data.tail())

# Display basic information about the dataset
print("\nDataset Information:")
print(data.info())

# Display summary statistics of the dataset
print("\nSummary Statistics:")
print(data.describe())  

# Display the shape and data types of the dataset
print("\nDataset Shape:", data.shape)
print("Data Types:\n", data.dtypes)

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(data.duplicated().sum())

# Check unique values in categorical columns
print("\nDepartment Counts:")
print(data["Department"].value_counts())

print("\nGender Counts:")
print(data["Gender"].value_counts())

# Convert Join_Date into datetime
data["Join_Date"] = pd.to_datetime(data["Join_Date"])

print("\nUpdated Data Types:")
print(data.dtypes)

# Extract date information
data["Join_Year"] = data["Join_Date"].dt.year
data["Join_Month"] = data["Join_Date"].dt.month
data["Join_Day"] = data["Join_Date"].dt.day

print("\nDate Information:")
print(data[["Name", "Join_Date", "Join_Year", "Join_Month", "Join_Day"]])

# Feature Engineering

# Calculate total marks
data["Total_Marks"] = (
    data["Math"] +
    data["Python"] +
    data["Statistics"]
)

# Calculate average marks
data["Average_Marks"] = data[
    ["Math", "Python", "Statistics"]
].mean(axis=1)

data["Grade"] = np.where(
    data["Average_Marks"] >= 90, "A",
    np.where(data["Average_Marks"] >= 75, "B", "C")
)

# Display results
print("\nStudent Performance:")
print(data[[
    "Name", "Total_Marks",
    "Average_Marks", "Grade"
]])

# Department-wise Performance

department_performance = data.groupby("Department").agg(
    Average_Marks=("Average_Marks", "mean"),
    Total_Students=("Student_ID", "count"),
    Average_Attendance=("Attendance", "mean"),
    Average_Study_Hours=("Study_Hours", "mean")
)

print("\nDepartment-wise Performance:")
print(department_performance.round(2))

# Find the department with the highest average marks

top_department = department_performance[
    "Average_Marks"
].idxmax()

highest_average = department_performance[
    "Average_Marks"
].max()

print("\nTop Performing Department:", top_department)
print("Highest Average Marks:", round(highest_average, 2))

# Find Top 5 Students

top_5_students = data.nlargest(5, "Average_Marks")

print("\nTop 5 Students:")
print(top_5_students[
    ["Name", "Department", "Average_Marks", "Grade"]
])

# Assign ranks to students

data["Rank"] = data["Average_Marks"].rank(
    ascending=False,
    method="dense"
)

# Display top 10 students
print("\nStudent Rankings:")
print(
    data.sort_values("Rank")[
        ["Name", "Average_Marks", "Rank"]
    ].head(10)
)

# Department-wise average marks
department_avg = data.groupby("Department")["Average_Marks"].mean()

# Student Performance Dashboard

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. Department-wise Average Marks
department_avg = data.groupby("Department")["Average_Marks"].mean()

axes[0, 0].bar(department_avg.index, department_avg.values)
axes[0, 0].set_title("Department-wise Average Marks")
axes[0, 0].set_xlabel("Department")
axes[0, 0].set_ylabel("Average Marks")


# 2. Distribution of Student Marks
axes[0, 1].hist(data["Average_Marks"], bins=5, edgecolor="black")
axes[0, 1].set_title("Distribution of Average Marks")
axes[0, 1].set_xlabel("Average Marks")
axes[0, 1].set_ylabel("Number of Students")


# 3. Top 5 Students
top_5 = data.nlargest(5, "Average_Marks").sort_values("Average_Marks")

axes[1, 0].barh(top_5["Name"], top_5["Average_Marks"])
axes[1, 0].set_title("Top 5 Students")
axes[1, 0].set_xlabel("Average Marks")


# 4. Study Hours vs Average Marks
axes[1, 1].scatter(data["Study_Hours"], data["Average_Marks"])
axes[1, 1].set_title("Study Hours vs Average Marks")
axes[1, 1].set_xlabel("Study Hours")
axes[1, 1].set_ylabel("Average Marks")


plt.tight_layout()
plt.savefig("student_performance_dashboard.png")
plt.show()

# Project Insights

print("\n========== PROJECT INSIGHTS ==========")

print("Total Students:", len(data))

print("Overall Average Marks:",
      round(data["Average_Marks"].mean(), 2))

print("Highest Scorer:",
      data.loc[data["Average_Marks"].idxmax(), "Name"])

print("Lowest Scorer:",
      data.loc[data["Average_Marks"].idxmin(), "Name"])

print("Average Study Hours:",
      round(data["Study_Hours"].mean(), 2))

print("Average Attendance:",
      round(data["Attendance"].mean(), 2))

print("Grade Distribution:")
print(data["Grade"].value_counts().sort_index())

print("======================================")