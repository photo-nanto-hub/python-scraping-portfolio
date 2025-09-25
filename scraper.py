import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

url = "https://example.com"
headers = {"User-Agent": "Mozilla/5.0"}
try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    time.sleep(1)
    soup = BeautifulSoup(response.text, "html.parser")
    articles = [{"title": item.text.strip(), "url": item.find("a")["href"] if item.find("a") else "N/A"} for item in soup.find_all("h2")]
    df = pd.DataFrame(articles)
    df.to_csv("news_articles.csv", index=False, encoding="utf-8-sig")
    print("CSV保存完了！")
    print(df.head())
except requests.exceptions.RequestException as e:
    print(f"エラー: {e}")

    
    