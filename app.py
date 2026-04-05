import streamlit as st
import requests
from datetime import datetime
import time

# ==========================================
# 👉 替换1：把你抓到的5个请求网址填在下面引号里
# ==========================================
API_URLS = {
    "左航": "https://m-vision.ketang.kuaishou.com/rest/lightks/wd/v2/course/trade/info?courseId=3071840", 
    "张极": "https://m-vision.ketang.kuaishou.com/rest/lightks/wd/v2/course/trade/info?courseId=3071750",
    "朱志鑫": "https://m-vision.ketang.kuaishou.com/rest/lightks/wd/v2/course/trade/info?courseId=3071752",
    "张泽禹": "https://m-vision.ketang.kuaishou.com/rest/lightks/wd/v2/course/trade/info?courseId=3071831",
    "苏新皓": "https://m-vision.ketang.kuaishou.com/rest/lightks/wd/v2/course/trade/info?courseId=3071755"
}

# ==========================================
# 👉 替换2：把你的 Cookie 填在下面引号里
# ==========================================
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Cookie": "did=web_064811ba33a669d3b4a09f5ae39b8029; userId=1668711125; kwpsecproductname=kuaishou-vision; kwssectoken=3Od3N51aWCYZp6wg2vdZvoKnV2G4/puyfTV4t/iJPWoeYZpBxeqaKAUS9E6fVhp+yj9A+cFxiJnBkYwhCWG+1Q==; kwscode=6c4811e87dd340a792d10922c506f53cad66eac1f00da2c2deb40f094ed6c0c9; kwfv1=PnGU+9+Y8008S+nH0U+0mjPf8fP08f+98f+nLlwnrIP9P9G98YPf8jPBQSweS0+nr9G0mD8B+fP/L98/qlPe4f8BPh+eqh8/cU+emDG9+j+eSj8eWMGAr7P0zD+980wBQY804S+AGlP9+0GfLFPnPl+0mY+fL980LhPAYY+0GEw/Z="
}

def get_real_sales(name):
    url = API_URLS.get(name)
    if not url or "填入" in url:
        return "请先配置网址"
    
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # 核心：根据你截图中的路径去精准挖出 soldNumber
        sold_num = data.get("data", {}).get("courseTradeInfo", {}).get("skuList", [{}])[0].get("soldNumber", "解析失败")
        return sold_num
        
    except Exception as e:
        return "网络异常/Cookie失效"

# =================网页界面设计=================
st.set_page_config(page_title="浪漫主义演唱会 单人机位销量监控", layout="wide")
st.title("🎤 2026年TOP登陆少年组合·浪漫主义·演唱会")
st.subheader("单人机位实时精准销量监控表")

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
st.write(f"最后刷新时间：**{now}**")

if st.button("🔄 获取最新实时销量", type="primary"):
    st.toast("正在向快手服务器请求最新数据...", icon="⏳")
    time.sleep(1) # 稍微停顿，防止请求过快被拦截

col1, col2, col3, col4, col5 = st.columns(5)

with col1: st.metric(label="左航", value=get_real_sales("左航"))
with col2: st.metric(label="张极", value=get_real_sales("张极"))
with col3: st.metric(label="朱志鑫", value=get_real_sales("朱志鑫"))
with col4: st.metric(label="张泽禹", value=get_real_sales("张泽禹"))
with col5: st.metric(label="苏新皓", value=get_real_sales("苏新皓"))

st.divider()
st.caption("⚠️ 数据直接来源于快手底层接口。如果全部显示异常，说明 Cookie 已过期，需重新按 F12 抓取更新。")
