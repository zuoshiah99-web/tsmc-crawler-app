import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

# 設定網頁標題
st.set_page_config(page_title="台積電即時股價看板", layout="centered")

def get_tsmc_data():
    url = "https://tw.stock.yahoo.com/quote/2330.TW"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        
        # 抓取股價 (使用較廣泛的選擇器)
        price_elements = soup.find_all("span", class_=lambda x: x and "Fz(32px)" in x)
        price = price_elements[0].text if price_elements else "N/A"
        
        # 抓取漲跌
        change_elements = soup.find_all("span", class_=lambda x: x and "Fz(20px)" in x)
        change = change_elements[0].text if change_elements else "N/A"
        
        return {
            "股票代號": "2330 台積電",
            "當前股價": price,
            "漲跌金額": change,
            "最後更新時間": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    except Exception as e:
        return {"Error": str(e)}

# Streamlit 介面設計
st.title("🚀 台積電 (2330) 即時監控")

if st.button('點我更新股價'):
    data = get_tsmc_data()
    
    if "Error" in data:
        st.error(f"抓取失敗: {data['Error']}")
    else:
        # 使用 Metric 元件顯示
        col1, col2 = st.columns(2)
        col1.metric("台積電 股價", f"{data['當前股價']} TWD")
        col2.metric("漲跌", data['漲跌金額'])
        
        st.write(f"🕒 數據更新於: {data['最後更新時間']}")
        
        # 顯示簡易表格
        df = pd.DataFrame([data])
        st.table(df)
else:
    st.info("請點擊上方按鈕獲取最新股價。")