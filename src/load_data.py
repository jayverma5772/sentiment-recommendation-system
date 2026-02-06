import pandas as pd

print("Starting load_data.py...")

df = pd.read_csv("data/GrammarandProductReviews.csv")

print("Dataset shape:", df.shape)
print("Columns:")
print(df.columns)
print("\nFirst 5 rows:")
print(df.head())
