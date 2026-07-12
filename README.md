# ESG Sentiment Tracker 🚀

A robust Data Engineering pipeline designed to extract real-time financial news, perform NLP-based sentiment analysis, and provide structured ESG (Environmental, Social, and Governance) insights.

## 🛠 Tech Stack
- **Language:** Python
- **API:** GNews API (Data Extraction)
- **NLP Library:** TextBlob (Sentiment Analysis)
- **Data Handling:** CSV, JSON, Pandas
- **Environment:** dotenv (Security)

## 🏗 Pipeline Architecture
1. **Extraction**: `fetch_news.py` connects to the GNews API to fetch the latest headlines for specific companies.
2. **Transformation**: The pipeline cleans the data and structures it for analysis.
3. **Analysis**: `analyze_sentiment.py` uses NLP to calculate polarity scores (-1 to 1) for every headline to determine if the market sentiment is Positive, Negative, or Neutral.
4. **Loading**: Results are exported into clean, structured CSV files for downstream reporting.

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/siyakumari-19/ESG-Sentiment-Tracker.git](https://github.com/siyakumari-19/ESG-Sentiment-Tracker.git)
