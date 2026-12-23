import pandas as pd
import numpy as np
import time

# Step 1: Load Titanic dataset
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)

# Save original dataset
df.to_csv("titanic.csv", index=False)

print("ORIGINAL DATASET")
print(df.head())

# Step 2: Inspect dataset
print("\nDATASET INFORMATION")
df.info()

print("\nSHAPE:", df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

# Step 3: Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())

df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)

df["Cabin"] = df["Cabin"].fillna("Unknown")

# Step 4: Remove duplicates
df = df.drop_duplicates()

# Step 5: Correct data types
df["Age"] = df["Age"].astype(int)

df["Fare"] = pd.to_numeric(df["Fare"], errors="coerce")

df["Fare"] = df["Fare"].fillna(df["Fare"].median())

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# Step 6: Filter data
print("\nPASSENGERS ABOVE AGE 30")

filtered = df[df["Age"] > 30]

print(filtered.head())

# Step 7: Sort data
print("\nPASSENGERS SORTED BY FARE")

sorted_df = df.sort_values(
    by="Fare",
    ascending=False
)

print(sorted_df.head())

# Step 8: Group and aggregate
print("\nAVERAGE AGE BY PASSENGER CLASS")

grouped = df.groupby("Pclass")["Age"].mean()

print(grouped)

print("\nTOTAL FARE BY PASSENGER CLASS")

total_fare = df.groupby("Pclass")["Fare"].sum()

print(total_fare)

# Step 9: NumPy vectorized calculation
ages = df["Age"].to_numpy()

start = time.perf_counter()

numpy_result = ages * 2

numpy_time = time.perf_counter() - start

# Step 10: Equivalent Python loop
start = time.perf_counter()

loop_result = []

for age in ages:
    loop_result.append(age * 2)

loop_time = time.perf_counter() - start

print("\nNUMPY VECTORIZED RESULT")
print(numpy_result[:10])

print("\nPYTHON LOOP RESULT")
print(loop_result[:10])

print("\nRESULTS MATCH")
print(np.array_equal(numpy_result, loop_result))

print("\nNUMPY EXECUTION TIME:", numpy_time)

print("PYTHON LOOP EXECUTION TIME:", loop_time)

# Step 11: Save cleaned dataset
df.to_csv("cleaned_titanic.csv", index=False)

print("\nCleaned dataset saved successfully!")