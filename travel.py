import streamlit as st
import random
from datetime import datetime, date

# ==========================================
# 1. 系統設定
# ==========================================
st.set_page_config(
    page_title="2026 玉里鎮旅遊攻略 (稻浪與溫泉融合版)",
    page_icon="🌾", # 金針花或稻穗
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. CSS 美學 (iPhone 深色模式/黑底黑字 修復專區，玉里特色微調)
# ==========================================
st.markdown("""
    <style>
    /* 1. 強制全站背景為柔和的金黃色/淺綠色，字體為深色 */
    .stApp {
        background-color: #FFE4B5; /* 金黃色 */
        font-family: "Microsoft JhengHei", sans-serif;
        color: #333333 !important;
    }
    
    /* 2. 強制所有一般文字元素為深色 */
    p, div, span, h1, h2, h3, h4, h5, h6, label, .stMarkdown {
        color: #333333 !important;
    }

    /* === 3. 核心修復：強制輸入框與選單在深色模式下維持「白底黑字」 === */
    /* 針對輸入框容器、下拉選單容器 */
    div[data-baseweb="select"] > div, 
    div[data-baseweb="input"] > div, 
    div[data-baseweb="base-input"] {
        background-color: #ffffff !important; /* 強制白底 */
        border: 1px solid #cccccc !important;
        color: #333333 !important; /* 強制黑字 */
    }
    
    /* 針對輸入框內的文字 (日期、打字) */
    input {
        color: #333333 !important;
    }
    
    /* 針對下拉選單內的文字 */
    div[data-baseweb="select"] span {
        color: #333333 !important;
    }
    
    /* 針對下拉選單彈出的列表 */
    ul[data-baseweb="menu"] {
        background-color: #ffffff !important;
    }
    li[data-baseweb="option"] {
        color: #333333 !important;
    }

    /* 針對 SVG 圖示 (如日曆icon、下拉箭頭) 強制轉深色 */
    svg {
        fill: #333333 !important;
        color: #333333 !important;
    }

    /* === 4. 特別加強：日期選單高亮 (使用者指定) === */
    div[data-testid="stDateInput"] > label {
        color: #C71585 !important; /* 深粉紅 */
        font-size: 24px !important; /* 加大字體 */
        font-weight: 900 !important;
        text-shadow: 0px 0px 5px rgba(255, 105, 180, 0.6);
        margin-bottom: 10px !important;
        display: block;
    }
    div[data-testid="stDateInput"] div[data-baseweb="input"] {
        border: 3px solid #FF1493 !important; /* 粗邊框 */
        background-color: #FFF5F7 !important;
        border-radius: 10px !important;
        box-shadow: 0 0 15px rgba(255, 20, 147, 0.3); /* 發光特效 */
    }

    /* 隱藏官方元件 */
    header {visibility: hidden;}
    footer {display: none !important;}
    
    /* 標題區 (維持白字，這裡需要反向設定) */
    .header-box {
        background: linear-gradient(135deg, #FF69B4 0%, #FFE4B5 100%);
        padding: 30px 20px;
        border-radius: 0 0 30px 30px;
        color: white !important;
        text-align: center;
        margin-bottom: 25px;
        box-shadow: 0 4px 15px rgba(255, 105, 180, 0.4);
        margin-top: -60px;
    }
    /* 標題區內的文字需強制反白，覆蓋上面的全域黑字 */
    .header-box h1, .header-box div, .header-box span {
        color: white !important;
    }
    .header-title { font-size: 28px; font-weight: bold; text-shadow: 1px 1px 3px rgba(0,0,0,0.2); }
    
    /* 輸入卡片 */
    .input-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
        border: 1px solid #FFE4E1;
        margin-bottom: 20px;
    }
    
    /* 按鈕 */
    .stButton>button {
        width: 100%;
        background-color: #FF1493;
        color: white !important;
        border-radius: 50px;
        border: none;
        padding: 12px 0;
        font-weight: bold;
        transition: 0.3s;
        font-size: 18px;
    }
    
    /* 資訊看板 */
    .info-box {
        background-color: #fffbea;
        border-left: 5px solid #FFD700;
        padding: 15px;
        border-radius: 5px;
        margin-bottom: 20px;
    }
    
    /* 時間軸 */
    .timeline-item {
        border-left: 3px solid #FF69B4;
        padding-left: 20px;
        margin-bottom: 20px;
        position: relative;
    }
    .timeline-item::before {
        content: '🌾'; # 金針花或稻穗
        position: absolute;
        left: -13px;
        top: 0;
        background: #FFE4B5; # 金黃色
        border-radius: 50%;
    }
    .day-header {
        background: #FFE4E1;
        color: #C71585 !important;
        padding: 5px 15px;
        border-radius: 15px;
        display: inline-block;
        margin-bottom: 15px;
        font-weight: bold;
    }
    .spot-title { font-weight: bold; color: #C71585 !important; font-size: 18px; }
    .spot-tag { 
        font-size: 12px; background: #FFE4E1; color: #D87093 !important; 
        padding: 2px 8px; border-radius: 10px; margin-right: 5px;
    }
    
    /* 住宿卡片 */
    .hotel-card {
        background: #F8F8FF;
        border-left: 5px solid #9370DB;
        padding: 10px;
        border-radius: 8px;
        margin-bottom: 10px;
    }
    .hotel-tag {
        font-size: 11px;
        background: #9370DB;
        color: white !important;
        padding: 2px 6px;
        border-radius: 8px;
        margin-right: 5px;
    }
    
    /* 景點名錄小卡 */
    .mini-card {
        background: white;
        padding: 10px;
        border-radius: 8px;
        border: 1px solid #eee;
        font-size: 14px;
        margin-bottom: 8px;
        border-left: 3px solid #FF69B4;
    }
    .flower-badge {
        background: #FF69B4; color: white !important; padding: 1px 5px; border-radius: 4px; font-size: 11px; margin-left: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 3. 核心數據庫 (玉里特色數據)
# ==========================================
all_spots_db = [
    # --- 【重點 1】玉里市區・文化 ---
    {"name": "玉里鐵橋 (玉里鐵馬道)", "region": "市區", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "兜風", "flower": "景觀", "fee": "免門票", "desc": "騎自行車橫跨秀姑巒溪，欣賞歐亞、菲律賓海板塊交界。"},
    {"name": "玉里神社遺址", "region": "市區", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "文化", "flower": "景觀", "fee": "免門票", "desc": "日治時期遺跡，俯瞰玉里市區。"},
    {"name": "玉里鎮公所 (客家埔)", "region": "市區", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "文化", "flower": "景觀", "fee": "免門票", "desc": "客家埔文化區，欣賞稻浪與客家建築。"},
    {"name": "台灣黑熊夢想館", "region": "市區", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "親子", "flower": "景觀", "fee": "免門票", "desc": "認識台灣黑熊與保育生態。"},
    {"name": "東豐拾穗農場", "region": "市區", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "生態", "flower": "景觀", "fee": "清潔費", "desc": "有機農場體驗，欣賞稻浪與蓮花。"},
    
    # --- 【重點 2】自然・景觀 (含金針花季) ---
    {"name": "赤科山金針花海", "region": "自然", "month": [8, 9], "type": "賞花", "flower": "金針花", "fee": "免門票", "desc": "全台知名金針花海，萬花齊放、稻浪相隨。"},
    {"name": "安通溫泉", "region": "自然", "month": [1, 2, 3, 4, 10, 11, 12], "type": "溫泉", "flower": "景觀", "fee": "清潔費/房費", "desc": "百年溫泉，享受美人湯，放鬆身心。"},
    {"name": "秀姑巒溪泛舟", "region": "自然", "month": [5, 6, 7, 8, 9, 10], "type": "熱血", "flower": "景觀", "fee": "泛舟費", "desc": "全台最熱門泛舟溪流，挑戰激流。"},
    {"name": "玉里鐵馬道 (客家埔自行車道)", "region": "自然", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "兜風", "flower": "景觀", "fee": "免門票", "desc": "騎自行車欣賞稻浪與田園風光。"},
    {"name": "客家埔・千禧亭", "region": "自然", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "景觀", "flower": "景觀", "fee": "免門票", "desc": "客家埔文化區，欣賞稻浪與客家建築。"},
    {"name": "羅山遊憩區 (富里連遊)", "region": "自然", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "景觀", "flower": "景觀", "fee": "免門票", "desc": "羅山瀑布、泥火山、大魚池景觀。"},

    # --- 【重點 3】部落・生態 ---
    {"name": "部落文化體驗 (例如：古風部落)", "region": "部落", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "文化", "flower": "文化", "fee": "洽詢部落", "desc": "認識原民文化、編織、美食。"},
    {"name": "部落文創工坊", "region": "部落", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "文化", "flower": "文化", "fee": "洽詢工坊", "desc": "欣賞原民文創產品、編織工藝。"},
    {"name": "東豐拾穗農場 (生態導覽)", "region": "部落", "month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "type": "生態", "flower": "生態", "fee": "清潔費", "desc": "有機農場生態導覽，認識稻作與蓮花。"},
]

# 美食數據庫
foods_db = [
    {"name": "玉里麵 (橋頭、阿婆、張家)", "type": "在地", "desc": "玉里特有扁麵，湯頭清甜。💰 $70-100", "price": "平價"},
    {"name": "橋頭臭豆腐", "type": "排隊", "desc": "玉里必吃，臭豆腐酥脆。💰 $70-100", "price": "平價"},
    {"name": "部落原民料理", "type": "特色", "desc": "認識原民文化、編織、美食。💰 洽詢部落", "price": "中高價"},
    {"name": "東豐拾穗農場 (有機餐)", "type": "生態", "desc": "有機農場餐點，新鮮美味。💰 洽詢農場", "price": "中價"},
    {"name": "阿婆燒仙草", "type": "甜點", "desc": "玉里老字號，燒仙草濃郁。💰 $40-60", "price": "平價"},
    {"name": "挫冰 (圓環挫冰)", "type": "甜點", "desc": "玉里老字號，挫冰配料多。💰 $40-60", "price": "平價"},
]

# 住宿數據庫
hotels_db = [
    # 安通溫泉區
    {"name": "安通溫泉大旅社", "region": "溫泉", "tag": "百年溫泉", "price": 3500, "desc": "百年溫泉大旅社，享受美人湯。"},
    {"name": "加賀屋溫泉飯店", "region": "溫泉", "tag": "和風", "price": 4200, "desc": "和風溫泉飯店，設施新穎。"},
    
    # 玉里市區
    {"name": "小棲地民宿", "region": "市區", "tag": "高CP值", "price": 1800, "desc": "玉里火車站附近，方便舒適。"},
    {"name": "玉里加賀屋溫泉飯店 - 玉里館", "region": "市區", "tag": "便利", "price": 2500, "desc": "玉里火車站附近，方便舒適。"},
    {"name": "象山民宿 (富里連遊)", "region": "市區", "tag": "平價", "price": 1200, "desc": "富里民宿，老字號民宿。"},
    
    # 赤科山區 (金針花季)
    {"name": "赤科山民宿 (金針花季限定)", "region": "花季", "tag": "花海", "price": 5000, "desc": "出門就是金針花海(極難訂)。"},
    {"name": "部落露營 (金針花季限定)", "region": "花季", "tag": "露營", "price": 3000, "desc": "部落露營体验，親近自然。"},
]

# ==========================================
# 4. 邏輯核心：動態行程生成演算法 (玉里客製化)
# ==========================================
def generate_dynamic_itinerary(travel_date, days_str, group, interest):
    m = travel_date.month
    
    # 1. 篩選當月可去的景點
    available_spots = [s for s in all_spots_db if m in s['month']]
    
    # 防呆：若該月無花，塞入常態景點
    if not available_spots:
        available_spots = [s for s in all_spots_db if s['flower'] in ["神木", "景觀"]]

    # 2. 根據興趣篩選
    if interest:
        available_spots = [s for s in available_spots if s['flower'] in interest or s['type'] in interest]

    # 3. 分區篩選
    city_spots = [s for s in available_spots if s['region'] == "市區"]
    natural_spots = [s for s in available_spots if s['region'] == "自然"]
    部落_spots = [s for s in available_spots if s['region'] == "部落"]
    
    if "一日" in days_str: day_count = 1
    elif "二日" in days_str: day_count = 2
    else: day_count = 3
    
    itinerary = {}
    
    # --- Day 1: 必去市區文化 + 美食 + 溫泉 ---
    # Day 1 上午
    top_picks = ["玉里鐵橋 (玉里鐵馬道)", "玉里神社遺址", "玉里鎮公所 (客家埔)"]
    d1_spot1 = next((s for s in city_spots if s['name'] in top_picks), city_spots[0])
    # Day 1 美食
    d1_food = foods_db[0] # 玉里麵
    # Day 1 下午
    d1_spot2 = next((s for s in natural_spots if "溫泉" in s['type']), natural_spots[0])
    
    itinerary[1] = [d1_spot1, d1_food, d1_spot2]
    
    # --- Day 2: 自然景觀 + 花季/部落 ---
    if day_count >= 2:
        # Day 2 上午：優先挑選自然景觀/花季
        d2_priority = ["赤科山金針花海", "秀姑巒溪泛舟", "羅山遊憩區 (富里連遊)", "客家埔・千禧亭"]
        d2_spot1 = next((s for s in natural_spots if s['name'] in d2_priority and s['name'] not in [s['name'] for s in itinerary[1] if 'name' in s]), None)
        if not d2_spot1: d2_spot1 = natural_spots[0] if natural_spots else city_spots[0]
        # Day 2 下午：部落/生態
        used_names = [s['name'] for s in itinerary[1] if 'name' in s] + [d2_spot1['name']]
        d2_pool = [s for s in Tribe_spots + city_spots if s['name'] not in used_names]
        d2_spot2 = d2_pool[0] if d2_pool else d2_spot1
            
        itinerary[2] = [d2_spot1, d2_spot2]

    # --- Day 3: 深度部落/自然 + 回程採買 ---
    if day_count == 3:
        used_names = [s['name'] for day in itinerary.values() for s in day if 'name' in s]
        d3_pool = [s for s in 部落_spots + natural_spots if s['name'] not in used_names]
        if not d3_pool: d3_pool = [s for s in available_spots if s['name'] not in used_names]
        
        d3_spot1 = d3_pool[0] if d3_pool else itinerary[1][0]
        d3_spot2 = {"name": "玉里市區 (採買豆干、文創)", "region": "市區", "flower": "人文", "type": "採買", "fee": "免門票", "desc": "回程購買在地名產與文創。"}
        
        itinerary[3] = [d3_spot1, d3_spot2]

    titles = {1: "❄️ 早春稻浪與文化", 2: "🌸 春季稻浪與泛舟", 3: "🍑 夏季泛舟與生態", 8: "🌼 金針花海大爆發", 9: "🌼 金針花海尾聲", 10: "🍂 秋季稻浪與溫泉", 11: "❄️ 冬季溫泉與稻浪", 12: "❄️ 冬季溫泉與文化"}
    status_title = titles.get(m, "🌲 四季稻浪與溫泉")
    
    return status_title, itinerary

# ================= ==========================
# 5. 頁面內容 (玉里客製化)
# ==========================================
st.markdown("""
    <div class="header-box">
        <div class="header-title">🌸 2026 玉里鎮旅遊攻略</div>
        <div class="header-subtitle">花蓮縣玉里鎮長 <b>蘇佐璽</b> 邀請您 ❤️</div>
    </div>
""", unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        # 日期選單 (CSS 已特別加強高亮)
        travel_date = st.date_input("📅 出發日期 (必填)", value=date(2026, 2, 14))
    with col2:
        days_str = st.selectbox("🕒 行程天數", ["一日遊 (快閃)", "二日遊 (過夜)", "三日遊 (深度)"])
        group = st.selectbox("👥 出遊夥伴", ["情侶/夫妻", "親子家庭", "長輩同行", "熱血獨旅"])
    
    interest = st.multiselect("👥 我的興趣", ["賞花", "溫泉", "文化", "美食", "兜風", "熱血"])
    
    if st.button("🚀 生成蘇鎮長推薦行程"):
        st.session_state['generated'] = True
    st.markdown('</div>', unsafe_allow_html=True)

if st.session_state.get('generated'):
    status_title, itinerary = generate_dynamic_itinerary(travel_date, days_str, group, interest)
    
    st.markdown(f"""
    <div class="info-box">
        <h4>{status_title}</h4>
        <p>為您規劃 <b>{travel_date.strftime('%Y/%m/%d')}</b> 出發的 <b>{group}</b> 行程！</p>
    </div>
    """, unsafe_allow_html=True)

    # --- 顯示行程 ---
    for day, spots in itinerary.items():
        st.markdown(f'<div class="day-header">Day {day}</div>', unsafe_allow_html=True)
        
        for i, spot in enumerate(spots):
            if 'type' in spot and spot['type'] == "排隊" or spot['type'] == "在地" or spot['type'] == "特色" or spot['type'] == "甜點":
                time_label = "☀️ 中午"
            else:
                time_label = "☀️ 上午" if i == 0 else "🌤️ 下午"
            
            if 'name' in spot:
                # 標籤生成
                tags_html = f'<span class="spot-tag">{spot["type"]}</span>'
                tags_html += f'<span class="spot-tag">{spot["flower"]}</span>'
                if spot['region'] == "部落": tags_html += '<span class="spot-tag" style="background:#E6E6FA;color:#4B0082!important;">部落秘境</span>'
                
                st.markdown(f"""
                <div class="timeline-item">
                    <div class="spot-title">{time_label}：{spot['name']}</div>
                    <div style="margin: 5px 0;">{tags_html}</div>
                    <div style="font-size: 14px; color: #555;">
                        💰 {spot['fee']} <br>
                        📝 {spot['desc']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            elif 'desc' in spot:
                # 美食推薦
                tags_html = f'<span class="spot-tag">{spot["type"]}</span>'
                tags_html += f'<span class="spot-tag">{spot["price"]}</span>'
                
                st.markdown(f"""
                <div class="timeline-item">
                    <div class="spot-title">{time_label}：{spot['name']}</div>
                    <div style="margin: 5px 0;">{tags_html}</div>
                    <div style="font-size: 14px; color: #555;">
                        📝 {spot['desc']}
                    </div>
                </div>
                """, unsafe_allow_html=True)

    # --- 美食推薦 ---
    st.markdown("### 🍜 蘇鎮長精選美食")
    for f in random.sample(foods_db, min(3, len(foods_db))):
        st.markdown(f"""
        <div class="hotel-card" style="border-left: 5px solid #FF1493;">
            <div style="font-weight:bold; color:#FF1493;">{f['name']} <span class="hotel-tag">{f['type']}</span> <span class="hotel-tag">{f['price']}</span></div>
            <div style="font-size:13px; color:#666; margin-top:3px;">
                📝 {f['desc']}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # --- 住宿推薦 (僅多日遊顯示) ---
    if "一日" not in days_str:
        st.markdown("### 🏨 蘇鎮長精選住宿")
        
        # 簡單篩選邏輯
        if travel_date.month in [8, 9]:
            rec_hotels = [h for h in hotels_db if h['region'] in ["花季", "部落"]]
        elif travel_date.month in [1, 2, 3, 4, 10, 11, 12]:
            rec_hotels = [h for h in hotels_db if h['region'] == "溫泉"]
        else:
            rec_hotels = [h for h in hotels_db if h['region'] == "市區"]
            
        # 隨機秀 3 間
        for h in random.sample(rec_hotels, min(3, len(rec_hotels))):
            st.markdown(f"""
            <div class="hotel-card">
                <div style="font-weight:bold; color:#483D8B;">{h['name']} <span class="hotel-tag">{h['tag']}</span></div>
                <div style="font-size:13px; color:#666; margin-top:3px;">
                    💲 {h['price']}起 | {h['desc']}
                </div>
            </div>
            """, unsafe_allow_html=True)

# --- 頁尾景點總覽 ---
with st.expander("📖 查看 2026 所有玉里熱點名錄"):
    st.markdown("#### 玉里鎮旅遊地圖總覽")
    # 依區域分類顯示
    for region in ["市區", "自然", "部落", "花季"]:
        if region == "花季" and travel_date.month not in [8, 9]:
            continue
        st.markdown(f"**【{region}區】**")
        if region == "花季":
            region_spots = [s for s in hotels_db if s['region'] == region]
        else:
            region_spots = [s for s in all_spots_db if s['region'] == region]
        cols = st.columns(2)
        for i, s in enumerate(region_spots):
            with cols[i % 2]:
                if 'flower' in s:
                    st.markdown(f"""
                    <div class="mini-card">
                        <b>{s['name']}</b> <span class="flower-badge">{s['flower']}</span><br>
                        <span style="color:#888; font-size:12px;">{s['desc']}</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="mini-card">
                        <b>{s['name']}</b> <span class="flower-badge">{s['tag']}</span><br>
                        <span style="color:#888; font-size:12px;">{s['desc']}</span>
                    </div>
                    """, unsafe_allow_html=True)
