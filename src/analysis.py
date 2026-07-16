import pandas as pd
import matplotlib.pyplot as plt
def print_basic_information(df):
    print(df.head())

    print("\nDataset Shape")
    print(df.shape)

    print("\nColumns")
    print(df.columns)

    print("\nDataset Information")
    df.info()

    print("\nStatistical Summary")
    print(df.describe())

def check_missing_values(df):
    print("\nMissing Values")
    print(df.isnull().sum())

def check_duplicates(df):
    print("\nDuplicate Records:")
    print(df.duplicated().sum())    

def analyze_attrition(df):
    print("\nAttrition Count:")
    print(df["Attrition"].value_counts())    

def analyze_department(df):
    department_attrition=pd.crosstab(df["Department"],df["Attrition"])
    print("\nDepartment-wise Attrition:")
    print(department_attrition)
    department_attrition.plot(kind="bar", figsize=(8,5))
    plt.title("Department-wise Employee Attrition")
    plt.xlabel("Department")
    plt.ylabel("Number of Employees")
    plt.xticks(rotation=0)
    plt.savefig("output/department_attrition.png")
    plt.show()

def analyze_job_role(df):
    job_role = df["JobRole"].value_counts()

    print("\nJob Role Distribution:")
    print(job_role)

    job_role.plot(kind="bar", figsize=(10,5))
    plt.title("Employees by Job Role")
    plt.xlabel("Job Role")
    plt.ylabel("Number of Employees")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("output/job_role_distribution.png")
    plt.show()

def analyze_overtime(df):
    overtime=df["OverTime"].value_counts()
    print("\nAnalyze OverTime:")
    print(overtime)
    overtime.plot(kind="bar", figsize=(10,5))
    plt.title("OverTime Distribution")
    plt.xlabel("Overtime")
    plt.ylabel("Number of Employees")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("output/overtime_distribution.png")
    plt.show()
