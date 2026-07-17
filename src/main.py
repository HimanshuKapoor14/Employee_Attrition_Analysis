import pandas as pd
from data_loader import load_data
from analysis import print_basic_information,check_missing_values,check_duplicates,analyze_attrition,analyze_department,analyze_job_role,analyze_overtime,salary_vs_attrition,experience_vs_attrition
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=load_data()
print_basic_information(df)
check_missing_values(df)
check_duplicates(df)
analyze_attrition(df)
attrition_count=df["Attrition"].value_counts()
plt.figure(figsize=(6,4))
attrition_count.plot(kind="bar")
plt.title("Employee Attrition Count")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")
plt.savefig("output/attrition_count.png")
plt.show()
analyze_department(df)
overtime_attrition = pd.crosstab(df["OverTime"], df["Attrition"])
print("\nOvertime vs Attrition:")
print(overtime_attrition)
overtime_attrition.plot(kind="bar", figsize=(6,5))
plt.title("Overtime vs Employee Attrition")
plt.xlabel("Overtime")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/overtime_attrition.png")
plt.show()
# Department-wise Attrition Rate (%)
attrition_rate = (
    df.groupby("Department")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("\nDepartment-wise Attrition Rate (%):")
print(attrition_rate.round(2))
# Average Monthly Income by Attrition
income_attrition = df.groupby("Attrition")["MonthlyIncome"].mean()
print("\nAverage Monthly Income by Attrition:")
print(income_attrition.round(2))
# Create Age Groups
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[18, 25, 35, 45, 60],
    labels=["18-25", "26-35", "36-45", "46-60"]
)
print("\nAge Groups Created Successfully!")
# Age Group vs Attrition
age_attrition = pd.crosstab(df["AgeGroup"], df["Attrition"])
print("\nAge Group vs Attrition:")
print(age_attrition)
# Age Group vs Attrition Chart
age_attrition.plot(kind="bar", figsize=(8,5))
plt.title("Age Group vs Employee Attrition")
plt.xlabel("Age Group")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/age_group_attrition.png")
plt.show()
# Job Role vs Attrition
job_role_attrition = pd.crosstab(df["JobRole"], df["Attrition"])
print("\nJob Role vs Attrition:")
print(job_role_attrition)
# Job Role vs Attrition Chart
job_role_attrition.plot(kind="bar", figsize=(12,6))
plt.title("Job Role vs Employee Attrition")
plt.xlabel("Job Role")
plt.ylabel("Number of Employees")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("output/job_role_attrition.png")
plt.show()
# Job Satisfaction vs Attrition
job_satisfaction = pd.crosstab(df["JobSatisfaction"], df["Attrition"])
print("\nJob Satisfaction vs Attrition:")
print(job_satisfaction)
# Job Satisfaction vs Attrition Chart
job_satisfaction.plot(kind="bar", figsize=(8,5))
plt.title("Job Satisfaction vs Employee Attrition")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/job_satisfaction_attrition.png")
plt.show()
# Correlation Matrix
correlation = df.select_dtypes(include=["int64", "float64"]).corr()
print("\nCorrelation Matrix:")
print(correlation)
# Correlation Heatmap
plt.figure(figsize=(12,8))
sns.heatmap(
    correlation,
    cmap="coolwarm",
    annot=False
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("output/correlation_heatmap.png")
plt.show()
analyze_job_role(df)
analyze_overtime(df)
salary_vs_attrition(df)
experience_vs_attrition(df)