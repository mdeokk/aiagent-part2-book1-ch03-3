import requests
from bs4 import BeautifulSoup

url = "https://news.naver.com/section/104" 
""
headers = {"User-Agent": "Mozilla/5.0"}

resp = requests.get(url, headers=headers)
resp.raise_for_status()

soup = BeautifulSoup(resp.text, "html.parser")

# 헤드라인 뉴스 리스트 선택
items = soup.select("ul.sa_list > li.sa_item")

results = []

for item in items:
    # 제목
    title_tag = item.select_one("strong.sa_text_strong")
    title = title_tag.get_text(strip=True) if title_tag else None
    
    # 이미지 URL (lazy load = data-src)
    img_tag = item.select_one("div.sa_thumb img")
    img = img_tag.get("data-src") if img_tag else None

    # 둘 중 하나라도 없으면 스킵해도 OK
    if title:
        results.append({"title": title, "img": img})

# 출력 테스트
for i, r in enumerate(results, 1):
    print(f"{i}. {r['title']}")
    print("이미지:", r["img"])
    print("-" * 50)
