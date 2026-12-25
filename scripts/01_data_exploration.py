import pandas as pd

# Loading the Dataset
file_path = "../data/students_performance.csv"
df = pd.read_csv(file_path)

# Dataset Information
print("Dataset Shape:", df.shape)
print("\nColumns:\n", df.columns.tolist())
print("\nMissing Values:\n", df.isnull().sum())
print("\nBasic Statistics:\n", df.describe())

# Basic Distributions
print("\nGender Distribution:")
print(df["gender"].value_counts())

print("\nLunch Type Distribution:")
print(df["lunch"].value_counts())

print("\nTest Preparation Distribution:")
print(df["test preparation course"].value_counts())

# Average scores in different Subjects
df["average_score"] = df[["math score", "reading score", "writing score"]].mean(axis=1)

print("\nOverall Average Score:", round(df["average_score"].mean(), 2))

print("\nAverage Score by Gender:")
print(df.groupby("gender")["average_score"].mean().round(2))

print("\nAverage Score by Lunch Type:")
print(df.groupby("lunch")["average_score"].mean().round(2))

print("\nAverage Score by Test Preparation:")
print(df.groupby("test preparation course")["average_score"].mean().round(2))