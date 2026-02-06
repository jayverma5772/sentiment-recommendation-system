📦 Sentiment-Based Product Recommendation System
                                     🔍 Problem Statement

Customer reviews contain valuable insights about product quality, brand perception, and user preferences.
The objective of this project is to analyze large-scale customer reviews, extract sentiment, understand brand & category affinity, and build a sentiment-aware product recommendation system.

📊 Dataset

Total reviews: 71,044
Source: Product & Grammar Reviews Dataset
Initial columns: 25
Final columns used:
brand
categories
reviews.rating
reviews.text



🛠️ Tech Stack
Language: Python
Libraries:
pandas, numpy
nltk
vaderSentiment
scikit-learn
matplotlib, seaborn
Environment: Virtual Environment (venv)
IDE: VS Code

⚙️ Project Architecture
sentiment_recommendation/
│
├── data/
│   ├── GrammarandProductReviews.csv
│   ├── clean_reviews.csv
│   └── sentiment_reviews.csv
│
├── src/
│   ├── load_data.py
│   ├── preprocess.py
│   ├── sentiment.py
│   └── recommend.py
│
├── requirements.txt
├── Dockerfile
└── README.md

🔄 Workflow & Approach
1️⃣ Data Loading

Loaded CSV dataset using pandas

Inspected structure, column names, and missing values

2️⃣ Data Preprocessing

Selected only relevant columns

Renamed columns for readability

Removed missing reviews

Cleaned text (lowercase, removed punctuation & symbols)

Saved cleaned dataset

3️⃣ Sentiment Analysis

Used VADER Sentiment Analyzer

Classified reviews into:

Positive

Negative

Neutral

Handled real-world noisy data (NaN, non-string values)

4️⃣ Brand & Category Insights

Identified top brands with highest positive sentiment

Identified top categories loved by users

Aggregated sentiment at brand & category level

5️⃣ Recommendation System

Content-based

Sentiment-aware

Filters products by category keywords

Recommends products with positive sentiment

🧪 Sample Output
🔹 Top Brands by Positive Sentiment
Clorox
Universal Home Video
Tide
Disney
Olay

🔹 Sample Recommendations (Music)
Universal Music – Positive – Rating: 5
Disney – Positive – Rating: 4

🔹 Sample Recommendations (Food)
Lundberg – Positive – Rating: 5
Windex – Neutral/Negative Mixed Feedback

▶️ How to Run the Project
Step 1: Activate Virtual Environment
venv\Scripts\Activate.ps1

Step 2: Install Dependencies
pip install -r requirements.txt

Step 3: Load Dataset
python src/load_data.py

Step 4: Preprocess Data
python src/preprocess.py

Step 5: Run Sentiment Analysis
python src/sentiment.py

Step 6: Generate Recommendations
python src/recommend.py

🚀 Key Highlights

Real-world noisy data handling
Explainable NLP-based sentiment model
Cold-start friendly recommendation logic
Scalable & modular code structure
Recruiter-friendly & production-ready pipeline

🔮 Future Improvements

Aspect-based sentiment analysis
User-personalized recommendations
Flask API for real-time inference
Deep learning–based sentiment models
Dashboard for visual analytics

📌 Conclusion

This project demonstrates an end-to-end NLP pipeline, from raw customer reviews to actionable insights and recommendations.
It showcases practical skills in data preprocessing, sentiment analysis, recommendation systems, and software structuring.
• Visualized sentiment distribution and brand-level insights using Matplotlib and Seaborn
• Verified alignment between user ratings and sentiment predictions
