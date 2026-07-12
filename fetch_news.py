import requests
import json
import os
from dotenv import load_dotenv

# Load the API key from the .env file
load_dotenv()
API_KEY = os.getenv('GNEWS_API_KEY')

def get_news():
    company_name = input("Enter the company name to fetch news for: ")
    
    # Ensure the data directory exists
    if not os.path.exists('data'):
        os.makedirs('data')

    # API URL for GNews
    url = f"https://gnews.io/api/v4/search?q={company_name}&apikey={API_KEY}&lang=en&max=5"
    
    print(f"Fetching news for {company_name}...")
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        articles = data.get('articles', [])
        
        file_path = f"data/{company_name}_news.json"
        with open(file_path, "w", encoding='utf-8') as f:
            json.dump(articles, f, indent=4)
        print(f" Success! Data saved to {file_path}")
    else:
        print(f" Error: Received status code {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    get_news()