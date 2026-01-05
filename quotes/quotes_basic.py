import requests
from bs4 import BeautifulSoup

url = "https://news.naver.com/section/105/"
response = requests.get(url)
response.raise_for_status()

# print(response.text)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.select("div.sa_item_flex")

for i, quote in enumerate(quotes, 1):
    text = quote.select_one(".sa_text_strong").get_text(strip=True)
    print(text)
    # author = quote.select_one("small.author").get_text(strip=True)
    # print(f"{i}. {text} - {author}")
