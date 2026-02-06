import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Starting visualization...")

# Load sentiment data
df = pd.read_csv("data/sentiment_reviews.csv")

# -------------------------------
# 1️⃣ Sentiment Distribution
# -------------------------------
plt.figure(figsize=(6,4))
sns.countplot(x="sentiment", data=df)
plt.title("Overall Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.show()

# -------------------------------
# 2️⃣ Top 10 Brands by Positive Reviews
# -------------------------------
top_brands = (
    df[df["sentiment"] == "positive"]
    .groupby("brand")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(8,5))
top_brands.plot(kind="bar")
plt.title("Top 10 Brands with Positive Reviews")
plt.xlabel("Brand")
plt.ylabel("Positive Review Count")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# -------------------------------
# 3️⃣ Ratings vs Sentiment
# -------------------------------
plt.figure(figsize=(6,4))
sns.boxplot(x="sentiment", y="rating", data=df)
plt.title("Ratings vs Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Rating")
plt.tight_layout()
plt.show()

print("Visualization completed!")
