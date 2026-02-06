import pandas as pd

print("Starting recommendation system...")

# Load sentiment data
df = pd.read_csv("data/sentiment_reviews.csv")

# Ensure text safety
df["category"] = df["category"].fillna("")

# ---------- BRAND INSIGHTS ----------
print("\nTop brands by positive reviews:")
brand_positive = (
    df[df["sentiment"] == "positive"]
    .groupby("brand")
    .size()
    .sort_values(ascending=False)
    .head(10)
)
print(brand_positive)

# ---------- CATEGORY INSIGHTS ----------
print("\nTop categories by positive sentiment:")
category_positive = (
    df[df["sentiment"] == "positive"]
    .groupby("category")
    .size()
    .sort_values(ascending=False)
    .head(10)
)
print(category_positive)

# ---------- RECOMMENDATION FUNCTION ----------
def recommend_products(category_keyword, top_n=5):
    filtered = df[df["category"].str.contains(category_keyword, case=False)]
    positive = filtered[filtered["sentiment"] == "positive"]
    return positive[["brand", "category", "rating", "review"]].head(top_n)

# ---------- SAMPLE OUTPUT ----------
print("\nSample recommendations for 'music':")
print(recommend_products("music"))

print("\nSample recommendations for 'food':")
print(recommend_products("food"))
