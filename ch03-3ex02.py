import matplotlib.pyplot as plt
import pandas as pd

# 한글 폰트 설정 (Windows)
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# API 수집 데이터 예시
df = pd.DataFrame({
    "views": [120, 180, 220, 260, 300, 340, 380, 420, 500, 560]
})

# 히스토그램 작성
plt.hist(df["views"], bins=5)

# 그래프 설정
plt.title("기사 조회 수 분포")
plt.xlabel("조회 수")
plt.ylabel("기사 수")

plt.show()
