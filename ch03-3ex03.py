import matplotlib.pyplot as plt
import pandas as pd

# 한글 폰트 설정 (Windows)
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

df = pd.DataFrame({
    "media_A": [120, 200, 280, 360, 420],
    "media_B": [80, 150, 230, 300, 390]
})

plt.hist(df["media_A"], bins=5, alpha=0.7, label="A신문")
plt.hist(df["media_B"], bins=5, alpha=0.7, label="B신문")

plt.title("매체별 기사 조회 수 분포 비교")
plt.xlabel("조회 수")
plt.ylabel("기사 수")
plt.legend(loc="upper right")

plt.show()

