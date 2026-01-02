import pandas as pd
import matplotlib.pyplot as plt

# 한글 폰트 설정 (Windows)
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

df = pd.DataFrame({
    "media": ["A신문", "A신문", "B신문", "B신문"],
    "views": [300, 420, 180, 260]
})

grouped = df.groupby("media")["views"].mean()

grouped.plot(kind="bar", title="매체별 평균 조회 수")
plt.xlabel("매체")
plt.ylabel("평균 조회 수")

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.hist(df["views"])
plt.title("조회 수 분포")

plt.subplot(1,2,2)
grouped.plot(kind="bar")
plt.title("매체별 평균 조회 수")

plt.tight_layout()
plt.show()
