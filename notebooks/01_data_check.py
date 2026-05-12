import pandas as pd

df = pd.read_csv("data/raw/milk.csv")

print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nSample:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nClass distribution:")
print(df["quality"].value_counts())