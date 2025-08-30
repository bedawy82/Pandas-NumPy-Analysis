# /Pandas_NumPy_Project/df_creation.py
import pandas as pd
import numpy as np

# Create DataFrame from list of dictionaries
data_list = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 30},
    {"name": "Charlie", "age": 22}
]
df_list = pd.DataFrame(data_list)
print("\nFrom list of dictionaries:")
print(df_list.head())

# Create DataFrame from NumPy array
array_data = np.array([[1, 2], [3, 4], [5, 6]])
df_array = pd.DataFrame(array_data, columns=["A", "B"])
print("\nFrom NumPy array:")
print(df_array.head())

# Create DataFrame from plain dictionary
dict_data = {
    "Product": ["Book", "Pen", "Notebook"],
    "Price": [12.99, 1.99, 4.50]
}
df_dict = pd.DataFrame(dict_data)
print("\nFrom plain dictionary:")
print(df_dict.head())

# Column selection
print("\nSelect column (name):")
print(df_list["name"])

# Row filtering: age > 23
print("\nFilter rows (age > 23):")
print(df_list[df_list["age"] > 23])


# /Pandas_NumPy_Project/df_clean_merge.py
# Create and clean DataFrames, then perform merges

# Create DataFrame 1 with NaNs
df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Alice", "Bob", None],
    "Score": [85, None, 78]
})

# Create DataFrame 2
df2 = pd.DataFrame({
    "ID": [2, 3, 4],
    "Course": ["Math", "Science", "History"]
})

# Fill missing values in df1
df1_filled = df1.fillna({"Name": "Unknown", "Score": df1["Score"].mean()})
print("\nFilled NaNs in df1:")
print(df1_filled)

# Drop rows with any missing values in df1
df1_dropped = df1.dropna()
print("\nDropped rows with NaNs in df1:")
print(df1_dropped)

# Perform inner merge on ID
inner_merged = pd.merge(df1, df2, on="ID", how="inner")
print("\nInner Merge:")
print(inner_merged)

# Perform outer merge on ID
outer_merged = pd.merge(df1, df2, on="ID", how="outer")
print("\nOuter Merge:")
print(outer_merged)


# /Pandas_NumPy_Project/df_numpy_analysis.py
# Create numeric DataFrame, analyze with NumPy, and normalize

# Create numeric DataFrame
data = {
    "Student": ["Alice", "Bob", "Charlie"],
    "Math": [85, 78, 92],
    "Science": [88, 74, 90],
    "English": [90, 80, 85]
}
df_scores = pd.DataFrame(data)

# Calculate mean and std for each subject
mean_scores = np.mean(df_scores.iloc[:, 1:], axis=0)
std_scores = np.std(df_scores.iloc[:, 1:], axis=0)

print("\nSubject Means:")
print(mean_scores)
print("\nSubject Standard Deviations:")
print(std_scores)

# Normalize scores (z-score)
df_normalized = df_scores.copy()
df_normalized.iloc[:, 1:] = (df_scores.iloc[:, 1:] - mean_scores) / std_scores

print("\nOriginal Scores:")
print(df_scores)
print("\nNormalized Scores:")
print(df_normalized)
