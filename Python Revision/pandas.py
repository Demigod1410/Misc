import sys
from pathlib import Path

# This file is named pandas.py per request; remove its directory from import
# search path so `import pandas` resolves to the installed package.
_script_dir = str(Path(__file__).resolve().parent)
sys.path = [p for p in sys.path if Path(p).resolve() != Path(_script_dir).resolve()]
if "" in sys.path:
    sys.path.remove("")

import numpy as np
import pandas as pd


# Q2: DataFrame from a dictionary with index labels
exam_data = {
    "name": ["Anastasia", "Dima", "Katherine", "James", "Emily", "Michael", "Matthew", "Laura", "Kevin", "Jonas"],
    "score": [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8, 19],
    "attempts": [1, 3, 2, 3, 2, 3, 1, 1, 2, 1],
    "qualify": ["yes", "no", "yes", "no", "no", "yes", "yes", "no", "no", "yes"],
}
labels = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]

df = pd.DataFrame(exam_data, index=labels)
df = df[["attempts", "name", "qualify", "score"]]
print("Q2 - DataFrame from dictionary with index labels:")
print(df)


# DataFrame from a list of dictionaries
records = [
    {"name": "Alice", "age": 24, "score": 85},
    {"name": "Bob", "age": 30, "score": 90},
    {"name": "Charlie", "age": 22, "score": 78},
    {"name": "Diana", "age": 28, "score": 92},
]

df_from_list = pd.DataFrame(records)
print("\nDataFrame from a list of dictionaries:")
print(df_from_list)


# Exam dataset (names, marks, etc.) as a DataFrame
exam_data = {
    "name": ["Anastasia", "Dima", "Katherine", "James", "Emily", "Michael"],
    "marks": [88, 74, 91, 65, 79, 95],
    "subject": ["Math", "Science", "Math", "English", "Science", "Math"],
    "passed": [True, True, True, False, True, True],
}

df1 = pd.DataFrame(exam_data)
max_marks = 100
df1["percentage"] = (df1["marks"] / max_marks) * 100
print("\nExam dataset (df1):")
print(df1)
