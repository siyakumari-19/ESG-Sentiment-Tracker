import json
import csv
from textblob import TextBlob
import os

def get_sentiment(text):
    # Polarity ranges from -1 (Negative) to 1 (Positive)
    analysis = TextBlob(str(text))
    return analysis.sentiment.polarity

def process_sentiment():
    company = input("Enter the company name to analyze: ")
    input_file = f'data/{company}_news.json'
    output_file = f'data/{company}_sentiment_results.csv'

    if not os.path.exists(input_file):
        print(f" Error: {input_file} not found. Please run fetch_news.py first.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        articles = json.load(f)

    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Title', 'Sentiment_Score', 'Label'])
        
        print(f"\n--- Analyzing {len(articles)} articles ---")
        for article in articles:
            title = article.get('title', 'No Title')
            score = get_sentiment(title)
            
            # Determine sentiment label
            label = "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"
            
            writer.writerow([title, score, label])
            print(f"Processed: {title[:30]}... | Score: {score:.2f} ({label})")

    print(f"\n Analysis complete! Results saved to {output_file}")

if __name__ == "__main__":
    process_sentiment()