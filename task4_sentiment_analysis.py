import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import pandas as pd

# Download VADER lexicon
nltk.download("vader_lexicon")


def analyze_sentiment(text_data):
  sia = SentimentIntensityAnalyzer()
  results = []

  for text in text_data:
    score = sia.polarity_scores(text)
    compound = score["compound"]

    if compound >= 0.05:
      sentiment = "Positive"
    elif compound <= -0.05:
      sentiment = "Negative"
    else:
      sentiment = "Neutral"

    results.append({
        "Text": text,
        "Compound_Score": compound,
        "Sentiment": sentiment,
    })

  return pd.DataFrame(results)


# Sample Data Analysis
if __name__ == "__main__":
  sample_reviews = [
      "The product quality is outstanding! Highly recommended.",
      "Decent performance for the price, but shipping was slow.",
      "Very disappointed with the item. It broke within two days.",
  ]

  df_sentiment = analyze_sentiment(sample_reviews)
  print(df_sentiment)
