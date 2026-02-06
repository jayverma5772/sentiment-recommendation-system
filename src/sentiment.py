import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

print("Starting sentiment analysis...")

# Load cleaned data
df = pd.read_csv("data/clean_reviews.csv")

# 🔧 FIX: Handle missing / non-string values
df["clean_review"] = df["clean_review"].fillna("").astype(str)

analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    score = analyzer.polarity_scores(text)["compound"]
    if score >= 0.05:
        return "positive"
    elif score <= -0.05:
        return "negative"
    else:
        return "neutral"

# Apply sentiment
df["sentiment"] = df["clean_review"].apply(get_sentiment)

# Save output
df.to_csv("data/sentiment_reviews.csv", index=False)

print("Sentiment analysis completed!")
print(df[["brand", "category", "rating", "sentiment"]].head())
