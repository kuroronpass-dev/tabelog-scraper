import streamlit as st
import pandas as pd

df = pd.read_csv("tabelog_ranking.csv")

df["評価"] = pd.to_numeric(df["評価"], errors="coerce")

st.title("大阪グルメ検索アプリ")

keyword = st.text_input("店名検索")

if keyword:
    df = df[df["店名"].str.contains(keyword, na=False)]

min_rating = st.slider("最低評価", 0.0, 5.0, 3.5)

df = df[df["評価"] >= min_rating]

st.dataframe(df)
