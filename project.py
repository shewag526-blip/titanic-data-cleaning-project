import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------
# LOAD DATASET
# -------------------------
df = pd.read_csv("tested.csv")   # Correct file name

print("First 5 rows:")
print(df.head())

# -------------------------
# BASIC INFO
# -------------------------
print("\nDataset Info:")
print(df.info())

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# -------------------------
# DATA CLEANING
# -------------------------

# Fill missing Age with median
if "Age" in df.columns:
    df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Fare with median
if "Fare" in df.columns:
    df["Fare"] = df["Fare"].fillna(df["Fare"].median())

# Fill missing Embarked with mode
if "Embarked" in df.columns:
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Drop Cabin column if present
if "Cabin" in df.columns:
    df.drop(columns=["Cabin"], inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# -------------------------
# VISUALIZATION
# -------------------------

# Survival count plot
if "Survived" in df.columns:
    sns.countplot(x="Survived", data=df)
    plt.title("Survival Count")
    plt.show()

# Age distribution plot
if "Age" in df.columns:
    sns.histplot(df["Age"], bins=20, kde=True)
    plt.title("Age Distribution")
    plt.show()

# -------------------------
# SAVE CLEANED DATASET
# -------------------------
df.to_csv("cleaned_tested.csv", index=False)

print("\nCleaned dataset saved as cleaned_tested.csv")