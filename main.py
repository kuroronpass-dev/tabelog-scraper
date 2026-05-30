import csv
import time
import pandas as pd
import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0"
}

with open("tabelog.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)

    # CSVヘッダー
    writer.writerow(["店名", "リンク", "評価"])
    # 1〜5ページ取得
    for page in range(1, 6):

        url = f"https://tabelog.com/osaka/rstLst/{page}/"

        print(f"取得中: {url}")

        res = requests.get(url, headers=headers)

        soup = BeautifulSoup(res.text, "html.parser")

        # 店舗カード全体を取得
        items = soup.select(".list-rst")

        for item in items:

            # 店名
            name_tag = item.select_one(".list-rst__rst-name a")

            if not name_tag:
                continue

            name = name_tag.text.strip()
            link = name_tag["href"]

            # 評価
            rating_tag = item.select_one(".c-rating__val")

            rating = rating_tag.text.strip() if rating_tag else "なし"

            print(name, rating)

            # CSV保存
            writer.writerow([name, link, rating])

        # サーバー負荷対策
        time.sleep(1)

print("CSV保存完了")

# =========================
# pandasでランキング化
# =========================

df = pd.read_csv("tabelog.csv")

# 「なし」を除外
df = df[df["評価"] != "なし"]

# 評価を数値に変換
df["評価"] = df["評価"].astype(float)

# 高評価順
ranking = df.sort_values("評価", ascending=False)

# 上位10件表示
print(ranking.head(10))

# 保存
ranking.to_csv(
    "tabelog_ranking.csv",
    index=False,
    encoding="utf-8-sig"
)

print("ランキングCSV保存完了")
