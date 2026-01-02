import requests

url = "https://hn.algolia.com/api/v1/search"
params = {
    "query": "AI",
    "tags": "story"
}

response = requests.get(url, params=params)

print(response.status_code)
print(response.json().keys())

data = response.json()
articles = data["hits"]

for article in articles:
    title = article.get("title")
    created_at = article.get("created_at")
    print(title, created_at)

structured_data = []

for article in articles:
    structured_data.append({
        "title": article.get("title"),
        "author": article.get("author"),
        "date": article.get("created_at"),
        "url": article.get("url")
    })

import pandas as pd

df = pd.DataFrame(structured_data)
print(df.head())

from datetime import datetime

df["collected_at"] = datetime.now()
print(df.head())

from datetime import datetime

today = datetime.now().strftime("%Y-%m-%d")
df.to_csv(f"news_{today}.csv", index=False, encoding="utf-8-sig")
print("데이터 수집 및 저장 완료")
