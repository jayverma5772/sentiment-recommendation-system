import pandas as pd
import re

print("Starting preprocessing...")

# Load data
df = pd.read_csv("data/GrammarandProductReviews.csv")

# Keep only required columns
df = df[['brand', 'categories', 'reviews.rating', 'reviews.text']]

# Rename columns for simplicity
df.columns = ['brand', 'category', 'rating', 'review']

# Drop rows with missing reviews
df.dropna(subset=['review'], inplace=True)

# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

df['clean_review'] = df['review'].apply(clean_text)

# Save cleaned data
df.to_csv("data/clean_reviews.csv", index=False)

print("Preprocessing complete!")
print(df.head())
