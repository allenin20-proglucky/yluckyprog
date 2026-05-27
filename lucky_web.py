import streamlit as st
from datetime import datetime

# ==========================================
# 1. 核心萬年曆與男女陰陽大運演算法 (純原生)
# ==========================================
def get_heavenly_stem_of_date(year, month, day):
    base_date = datetime(2000, 1, 1)
    delta_days = (datetime(year, month, day) - base_date).days
    return ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"][delta_days % 10]

def get_bazi_details(year, month, day, hour, gender):
    base_date = datetime(2000, 1, 1)
    delta_days = (datetime(year, month, day) - base_date).days
    stems = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
    user_ri_yuan = stems[delta_days % 10]
    
    if month in [3, 4, 5]:    month_stage = "木旺"
    elif month in [6, 7, 8]:  month_stage = "火旺"
    elif month in [9, 10, 11]: month_stage = "金旺"
    else:                     month_stage = "水旺"
        
    if hour in [23, 0]:    birth_shizhi = "水"
    elif hour in [1, 2]:   birth_shizhi = "土"
    elif hour in [3, 4]:   birth_shizhi = "木"
    elif hour in [5, 6]:   birth_shizhi = "木"
    elif hour in [7, 8]:   birth_shizhi = "土"
    elif hour in [9, 10]:  birth_shizhi = "火"
    elif hour in [11, 12]: birth_shizhi = "火"
    elif hour in [13, 14]: birth_shizhi = "土"
    elif hour in [15, 16]: birth_shizhi = "金"
    elif hour in [17, 18]: birth_shizhi = "金"
    elif hour in [19, 20]: birth_shizhi = "土"
    else:                  birth_shizhi = "水"
        
    is_male = (gender == 1)
    if month_stage == "火旺":
        favor = "水" if is_male else "金"
    elif month_stage == "木旺":
        favor = "金" if is_male else "火"
    elif month_stage == "金旺":
        favor = "火" if is_male else "木"
    else:
        favor = "火" if is_male else "土"
        
    return user_ri_yuan, favor, birth_shizhi

def get_stem_clash_score(ri_yuan, stem, gender):
    clash_matrix = {
        "甲": {"甲": 2, "乙": -5, "丙": -8, "丁": -12, "戊": 5, "己": 8, "庚": -20, "辛": -10, "壬": 8, "癸": 12},
        "乙": {"甲": 8, "乙": 1, "丙": -12, "丁": -8, "戊": 8, "己": 5, "庚": 12, "辛": -20, "壬": 12, "癸": 8},
        "丙": {"甲": 8, "乙": 12, "丙": 2, "丁": -3, "戊": -8, "己": -15, "庚": 6, "辛": 10, "壬": -20, "癸": -12},
        "丁": {"甲": 12, "乙": 8, "丙": 5, "丁": 1, "戊": -15, "己": -8, "庚": 12, "辛": 6, "壬": -10, "癸": -20},
        "戊": {"甲": -20, "乙": -12, "丙": 12, "丁": 8, "戊": 2, "己": -3, "庚": -6, "辛": -8, "壬": 6, "癸": 8},
        "己": {"甲": -12, "乙": -20, "丙": 8, "丁": 12, "戊": 5, "己": 1, "庚": -8, "辛": -4, "壬": 8, "癸": 6},
        "庚": {"甲": 6, "乙": -4, "丙": -20, "丁": -12, "戊": 8, "己": 6, "庚": 2, "辛": -3, "壬": -5, "癸": -8},
        "辛": {"甲": -5, "乙": 8, "丙": -12, "丁": -20, "戊": 6, "己": 12, "庚": 5, "辛": 1, "壬": -8, "癸": -4},
        "壬": {"甲": -5, "乙": -8, "丙": 12, "丁": 8, "戊": -20, "己": -12, "庚": 12, "辛": 8, "壬": 2, "癸": -3},
        "癸": {"甲": -8, "乙": -4, "丙": 8, "丁": 12, "戊": -12, "己": -20, "庚": 8, "辛": 12, "壬": 5, "癸": 1}
    }
    base_clash = clash_matrix.get(ri_yuan, {}).get(stem, 0)
    gender_modifier = 22 if gender == 1 else -22
    return base_clash + gender_modifier

def get_shizhi_modifier(birth_shizhi, stem):
    stem_element = "木" if stem in ["甲","乙"] else "火" if stem in ["丙","丁"] else "土" if stem in ["戊","己"] else "金" if stem in ["庚","辛"] else "水"
    if birth_shizhi == stem_element: return 5
    elif birth_shizhi == "水" and stem_element == "木": return 10
    elif birth_shizhi == "木" and stem_element == "火": return 10
    elif birth_shizhi == "火" and stem_element == "土": return 10
    elif birth_shizhi == "土" and stem_element == "金": return 10
    elif birth_shizhi == "金" and stem_element == "水": return 10
    elif birth_shizhi == "金" and stem_element == "木": return -10
    elif birth_shizhi == "火" and stem_element == "金": return -10
    elif birth_shizhi == "水" and stem_element == "火": return -10
    elif birth_shizhi == "木" and stem_element == "土": return -10
    elif birth_shizhi == "土" and stem_element == "水": return -10
    return 0

def get_native_ascendant(month, hour):
    zodiacs = ["摩羯座", "水瓶座", "雙魚座", "白羊座", "金牛座", "雙子座", "巨蟹座", "獅子座", "處女座", "天秤座", "天蠍座", "射手座"]
    shift = (month - 1) * 2 + (hour // 2)
    return zodiacs[shift % 12]

# ==========================================
# 2. 多國語言字典
# ==========================================
LANG_DICT = {
    "zh_tw": {
        "title": "🔮 大師級 每日開運與商務談判指南",
        "lang_label": "切換語言 / Language:",
        "birth_section": "【 1. 輸入出生資料 】",
        "year": "年", "month": "月", "day": "日", "hour": "時", "minute": "分",
        "gender_label": "您的性別：", "male": "男命 ♂", "female": "女命 ♀",
        "know_time": "我知道精準出生時辰", "unknown_time": "我不知道精準時辰 (開啟氣場測驗)",
        "q_section": "【 2. 氣場特質盲測 】",
        "q1_title": "您的身形體態接近？",
        "q1_a": "A. 骨骼明顯偏瘦長", "q1_b": "B. 圓潤肉質柔軟水腫", "q1_c": "C. 線條硬朗肌肉緊實",
        "q2_title": "初次見面他人對您的第一印象？",
        "q2_a": "A. 距離感高冷聰明", "q2_b": "B. 親切溫柔有氣質", "q2_c": "C. 氣場強大自信脾氣急",
        "q3_title": "您大腦最清醒的時間？",
        "q3_a": "A. 夜貓子型越夜越美麗", "q3_b": "B. 晨型人日間效率高",
        "btn_calculate": "🔮 開始大師開運測算 🔮",
        "result_section": "【 3. 今日大師開運指南 】",
        "target_date_label": "測特別日期:", "score": "今日綜合評分：", "ascendant": "上升星座：",
        "lucky_color": "今日幸運穿搭：", "avoid_color": "應避開顏色：", "best_hours": "商務黃金時間：",
        "direction": "談判座位靠山：", "tips": "大師錦囊：",
        "simulated_alert": "⚠️ 提示：目前使用外在氣場反推運勢，若有精準時辰測算將更為極致。"
    },
    "zh_cn": {
        "title": "🔮 大师级 每日开运与商务谈判指南",
        "lang_label": "切换语言 / Language:",
        "birth_section": "【 1. 输入出生资料 】",
        "year": "年", "month": "月", "day": "日", "hour": "时", "minute": "分",
        "gender_label": "您的性别：", "male": "男命 ♂", "female": "女命 ♀",
        "know_time": "我知道精准出生时辰", "unknown_time": "我不知道精准时辰 (开启气场测验)",
        "q_section": "【 2. 气场特质盲测 】",
        "q1_title": "您的身形体态接近？",
        "q1_a": "A. 骨骼明显偏瘦长", "q1_b": "B. 圆润肉质柔软水肿", "q1_c": "C. 线条硬朗肌肉紧实",
        "q2_title": "初次见面他人对您的第一印象？",
        "q2_a": "A. 距离感高冷聪明", "q2_b": "B. 亲切温柔有气质", "q2_c": "C. 气场强大自信脾气急",
        "q3_title": "您天最清醒的時間？",
        "q3_a": "A. 夜猫子型越夜越美丽", "q3_b": "B. 晨型人日间效率高",
        "btn_calculate": "🔮 开始大师开运测算 🔮",
        "result_section": "【 3. 今日大师开运指南 】",
        "target_date_label": "测特别日期:", "score": "今日综合评分：", "ascendant": "上升星座：",
        "lucky_color": "今日幸运穿搭：", "avoid_color": "应避开颜色：", "best_hours": "商务黄金时间：",
        "direction": "谈判座位靠山：", "tips": "大师指南：",
        "simulated_alert": "⚠️ 提示：目前使用外在氣場反推運勢，若有精准时辰测算将更为极致。"
    },
    "en": {
        "title": "🔮 Master Fortune & Business Negotiation Guide",
        "lang_label": "Language:",
        "birth_section": "[ 1. Birth Information ]",
        "year": "Y", "month": "M", "day": "D", "hour": "H", "minute": "Min",
        "gender_label": "Your Sex: ", "male": "Male ♂", "female": "Female ♀",
        "know_time": "I know my exact birth time", "unknown_time": "I don't know my birth time (Aura Test)",
        "q_section": "[ 2. Aura Trait Test ]",
        "q1_title": "Your body frame type is close to?",
        "q1_a": "A. Bony Lean Hard to gain weight", "q1_b": "B. Round Soft Prone to water", "q1_c": "C. Athletic Muscular Fast paced",
        "q2_title": "First impression you give to strangers?",
        "q2_a": "A. Distant Cool Serious Smart", "q2_b": "B. Friendly Gentle Elegant", "q2_c": "C. Powerful Confident Direct Impatient",
        "q3_title": "When is your peak mental energy time?",
        "q3_a": "A. Night Owl Energized at night", "q3_b": "B. Morning Person Productive at day",
        "btn_calculate": "🔮 Start Master Calculation 🔮",
        "result_section": "[ 3. Today's Auspicious Guide ]",
        "target_date_label": "Calculate Special Date:", "score": "Daily Score: ", "ascendant": "Ascendant (AC): ",
        "lucky_color": "Lucky Outfit Colors: ", "avoid_color": "Colors to Avoid: ", "best_hours": "Golden Business Hours: ",
        "direction": "Negotiation Seating Facing: ", "tips": "Master's Tips: ",
        "simulated_alert": "⚠️ Notice: Using Aura Test estimation. Input exact time for 100% accuracy."
    }
}

# --- 網頁配置 ---
st.set_page_config(page_title="大師開運指南", page_icon="🔮", layout="centered")

lang_choice = st.selectbox("切換語言 / Language:", ["正體中文", "简体中文", "English"])
if lang_choice == "正體中文": current_lang = "zh_tw"
elif lang_choice == "简体中文": current_lang = "zh_cn"
else: current_lang = "en"

l = LANG_DICT[current_lang]
st.title(l["title"])

# 【 1. 輸入出生資料 】
st.header(l["birth_section"])
col1, col2, col3, col4, col5 = st.columns(5)
with col1: y = st.number_input(l["year"], min_value=1900, max_value=2100, value=1995)
with col2: m = st.number_input(l["month"], min_value=1, max_value=12, value=8)
with col3: d = st.number_input(l["day"], min_value=1, max_value=31, value=15)
with col4: h = st.number_input(l["hour"], min_value=0, max_value=23, value=14)
with col5: mn = st.number_input(l["minute"], min_value=0, max_value=59, value=30)

gender_str = st.radio(l["gender_label"], [l["male"], l["female"]])
gender = 1 if gender_str == l["male"] else 0

time_mode_str = st.radio("時辰模式：", [l["know_time"], l["unknown_time"]])
is_simulated = (time_mode_str == l["unknown_time"])

# 【 2. 氣場測驗區 】
if is_simulated:
    st.header(l["q_section"])
    q1_str = st.selectbox(l["q1_title"], [l["q1_a"], l["q1_b"], l["q1_c"]])
    q2_str = st.selectbox(l["q2_title"], [l["q2_a"], l["q2_b"], l["q2_c"]])
    q3_str = st.selectbox(l["q3_title"], [l["q3_a"], l["q3_b"]])

# 測特別日期
st.markdown("---")
st.subheader(l["target_date_label"])
col_t1, col_t2, col_t3 = st.columns(3)
with col_t1: tgt_y = st.number_input("測算年", min_value=2020, max_value=2100, value=2026)
with col_t2: tgt_m = st.number_input("測算月", min_value=1, max_value=12, value=5)
with col_t3: tgt_d = st.number_input("測算日", min_value=1, max_value=31, value=25)

# --- 計算與輸出層 ---
if st.button(l["btn_calculate"], use_container_width=True):
    stem = get_heavenly_stem_of_date(tgt_y, tgt_m, tgt_d)
    
    if not is_simulated:
        zodiac_name = get_native_ascendant(m, h)
        ri_yuan, favor, birth_shizhi = get_bazi_details(y, m, d, h, gender)
    else:
        zodiac_name = "雙子座"
        favor = "土"
        ri_yuan = "甲"
        birth_shizhi = "土"

    weight_map = {
        "木": {"甲": 42, "乙": 38, "丙": 32, "丁": 30, "戊": 25, "己": 28, "庚": 18, "辛": 20, "壬": 38, "癸": 40},
        "火": {"甲": 45, "乙": 42, "丙": 38, "丁": 35, "戊": 28, "己": 30, "庚": 22, "辛": 20, "壬": 18, "癸": 20},
        "土": {"甲": 25, "乙": 28, "丙": 42, "丁": 45, "戊": 38, "己": 40, "庚": 32, "辛": 35, "壬": 20, "癸": 22},
        "金": {"甲": 32, "乙": 30, "丙": 22, "丁": 20, "戊": 40, "己": 42, "庚": 38, "辛": 40, "壬": 32, "癸": 35},
        "水": {"甲": 45, "乙": 40, "丙": 28, "丁": 26, "戊": 20, "己": 18, "庚": 42, "辛": 45, "壬": 38, "癸": 36}
    }
    
    base_score = weight_map.get(favor, {}).get(stem, 35)
    clash_modifier = get_stem_clash_score(ri_yuan, stem, gender)
    shizhi_modifier = get_shizhi_modifier(birth_shizhi, stem)
    
    raw_score = base_score + clash_modifier + shizhi_modifier
    score = max(5, min(int(raw_score), 91))

    FIVE_ELEMENTS_MAP = {
        "木": {"colors": {"zh_tw": "綠色, 青色", "zh_cn": "绿色, 青色", "en": "Green, Cyan"}, "avoid": {"zh_tw": "白色", "zh_cn": "白色", "en": "White"}},
        "火": {"colors": {"zh_tw": "紅色, 紫色", "zh_cn": "红色, 紫色", "en": "Red, Purple"}, "avoid": {"zh_tw": "黑色", "zh_cn": "黑色", "en": "Black"}},
        "土": {"colors": {"zh_tw": "黃色, 咖啡色", "zh_cn": "黄色, 咖啡色", "en": "Yellow, Brown"}, "avoid": {"zh_tw": "綠色", "zh_cn": "绿色", "en": "Green"}},
        "金": {"colors": {"zh_tw": "白色, 銀灰色", "zh_cn": "白色, 银灰色", "en": "White, Silver-Gray"}, "avoid": {"zh_tw": "紅色", "zh_cn": "紅色", "en": "Red"}},
        "水": {"colors": {"zh_tw": "黑色, 藍色", "zh_cn": "黑色, 蓝色", "en": "Black, Blue"}, "avoid": {"zh_tw": "黃色", "zh_cn": "黄色", "en": "Yellow"}}
    }

    DAILY_FENGSHUI = {
        "甲": {"zh_tw": "東北方", "zh_cn": "东北方", "en": "Northeast"}, "己": {"zh_tw": "東北方", "zh_cn": "东北方", "en": "Northeast"},
        "乙": {"zh_tw": "西北方", "zh_cn": "西北方", "en": "Northwest"}, "庚": {"zh_tw": "西南方", "zh_cn": "西南方", "en": "Southwest"},
        "丙": {"zh_tw": "西南方", "zh_cn": "西南方", "en": "Southwest"}, "辛": {"zh_tw": "西南方", "zh_cn": "西南方", "en": "Southwest"},
        "丁": {"zh_tw": "正南方", "zh_cn": "正南方", "en": "South"},     "壬": {"zh_tw": "西北方", "zh_cn": "西北方", "en": "Northwest"},
        "戊": {"zh_tw": "東南方", "zh_cn": "東南方", "en": "Southeast"}, "癸": {"zh_tw": "正北方", "zh_cn": "正北方", "en": "North"}
    }

    color_data = FIVE_ELEMENTS_MAP.get(favor, FIVE_ELEMENTS_MAP["土"])
    lucky_c = color_data["colors"][current_lang]
    avoid_c = color_data["avoid"][current_lang]
    direction_c = DAILY_FENGSHUI.get(stem, {}).get(current_lang, "N/A")
    
    zodiac_trans = {
        "白羊座": {"zh_cn": "白羊座", "en": "Aries"}, "金牛座": {"zh_cn": "金牛座", "en": "Taurus"},
        "雙子座": {"zh_cn": "双子座", "en": "Gemini"}, "巨蟹座": {"zh_cn": "巨蟹座", "en": "Cancer"},
        "獅子座": {"zh_cn": "狮子座", "en": "Leo"}, "處女座": {"zh_cn": "处女座", "en": "Virgo"},
        "天秤座": {"zh_cn": "天秤座", "en": "Libra"}, "天蠍座": {"zh_cn": "天蝎座", "en": "Scorpio"},
        "射手座": {"zh_cn": "射手座", "en": "Sagittarius"}, "摩羯座": {"zh_cn": "摩羯座", "en": "Capricorn"},
        "水瓶座": {"zh_cn": "水瓶座", "en": "Aquarius"}, "雙魚座": {"zh_cn": "双鱼座", "en": "Pisces"}
    }
    asc_final = zodiac_trans.get(zodiac_name, {}).get(current_lang, zodiac_name)
    hours_str = "09:00 - 11:00" if stem in ["甲","丙","戊","庚","壬"] else "15:00 - 17:00"

    # 漂亮的網頁卡片輸出區
    st.header(l["result_section"])
    st.metric(label=l["score"], value=f"{score} 分")
    
    st.write(f"**{l['ascendant']}** {asc_final}")
    st.write(f"**{l['lucky_color']}** :green[{lucky_c}]")
    st.write(f"**{l['avoid_color']}** :red[{avoid_c}]")
    st.write(f"**{l['best_hours']}** {hours_str}")
    st.write(f"**{l['direction']}** 【{direction_c}】")
    
    st.markdown("---")
    st.subheader(l["tips"])
    if current_lang == "en":
        st.info(f"On {tgt_y}.{tgt_m}.{tgt_d}, sit with your back facing **{direction_c}** during important meetings to secure high negotiation leverage.")
    else:
        st.info(f"在 {tgt_y} 年 {tgt_m} 月 {tgt_d} 日當天重要商務談判時，請將椅背靠向【**{direction_c}**】，可藉當日天干之財神氣場化為靠山，大幅增加談判勝率。")

    if is_simulated:
        st.warning(l["simulated_alert"])