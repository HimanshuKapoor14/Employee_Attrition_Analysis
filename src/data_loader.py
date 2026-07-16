import pandas as pd


def load_data():
    """
    Load employee attrition dataset.
    """
    file_path = "dataset/employee_attrition1.csv"

    try:
        df = pd.read_csv(file_path)
        print("✅ Dataset Loaded Successfully!")
        return df

    except FileNotFoundError:
        print("❌ Dataset not found.")
        return None