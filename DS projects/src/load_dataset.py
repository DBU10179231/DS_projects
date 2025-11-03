
# ================================================
# load_dataset.py
# ================================================
"""
Utility module for loading datasets safely and consistently.
Ensures file paths are correct, checks existence, and returns a pandas DataFrame.
"""

import os
import pandas as pd


def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Loads a CSV dataset from the specified path.

    Parameters
    ----------
    file_path : str
        The full path to the dataset CSV file.

    Returns
    -------
    pd.DataFrame
        Loaded dataset as a pandas DataFrame.

    Raises
    ------
    FileNotFoundError
        If the given file path does not exist.
    pd.errors.EmptyDataError
        If the file is empty or invalid.
    """
    # Check if file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"❌ File not found at path: {file_path}")

    try:
        df = pd.read_csv(file_path)
        print(f"✅ Dataset loaded successfully from: {file_path}")
        print(f"📊 Shape: {df.shape}")
        print(f"📋 Columns: {list(df.columns)}\n")
        return df
    except pd.errors.EmptyDataError:
        raise pd.errors.EmptyDataError(f"⚠️ The file at {file_path} is empty or invalid.")
    except Exception as e:
        raise RuntimeError(f"⚠️ An error occurred while loading the dataset: {e}")


# Optional: Run directly to test standalone behavior
if __name__ == "__main__":
    sample_path = r"C:\Users\DBU\Desktop\DS projects\data\Diabetes Missing Data.csv"
    df = load_dataset(sample_path)
    print(df.head())
