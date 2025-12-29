import streamlit as st
import pandas as pd
import requests

# タイトル
st.title("広島市の過去30日間の気温変化")

# 広島市の緯度・経度
LATitude = 34.3853
LONGitude = 132.4553

# APIから過去30日間のデータを取得
url = f"https://api.open-meteo.com/v1/forecast?latitude={LATitude}&longitude={LONGitude}&past_days=30&hourly=temperature_2m&forecast_days=0"
response = requests.get(url)
data = response.json()

# データの整理（Pandasを使用）
df = pd.DataFrame({
    "日時": pd.to_datetime(data["hourly"]["time"]),
    "気温(℃)": data["hourly"]["temperature_2m"]
})

# 折れ線グラフの描画
st.line_chart(df.set_index("日時"))

st.write("データ元: Open-Meteo API")