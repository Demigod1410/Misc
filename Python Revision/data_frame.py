import numpy as np
import pandas as pd


def show_df_summary(df):
    """Print the DataFrame and its descriptive statistics."""
    print("DataFrame:")
    print(df)
    print("\nDescribe:")
    print(df.describe())


def create_df_from_dict():
    """Create a DataFrame from a dictionary and display it."""
    data = {"X": [78, 85, 96, 80, 86], "Y": [84, 94, 89, 83, 86], "Z": [86, 97, 96, 72, 83]}
    df = pd.DataFrame(data)
    print(df)
    return df


def create_exam_df():
    """Create and display a DataFrame from dictionary data with index labels."""
    exam_data = {
        "name": ["Anastasia", "Dima", "Katherine", "James", "Emily", "Michael", "Matthew", "Laura", "Kevin", "Jonas"],
        "score": [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8, 19],
        "attempts": [1, 3, 2, 3, 2, 3, 1, 1, 2, 1],
        "qualify": ["yes", "no", "yes", "no", "no", "yes", "yes", "no", "no", "yes"],
    }
    labels = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]
    df = pd.DataFrame(exam_data, index=labels)
    df = df[["attempts", "name", "qualify", "score"]]
    print(df)
    return df


df = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie", "Diana"],
        "Age": [24, 30, 22, 28],
        "Score": [85, 90, 78, 92],
        "Department": ["HR", "IT", "Finance", "IT"],
    }
)

if __name__ == "__main__":
    show_df_summary(df)
    print("\nDictionary DataFrame:")
    create_df_from_dict()
    print("\nExam DataFrame:")
    create_exam_df()
