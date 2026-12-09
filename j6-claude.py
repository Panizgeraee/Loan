import streamlit as st
import pickle
import base64

st.set_page_config(
    page_title="پیش‌بینی تایید وام",
    page_icon="🏦",
    layout="centered",
)

# ------------------------------------------------ تصویر پس‌زمینه (ساختمان بانک) ----
columns = "".join(
    f"<rect x='{228 + i * 100}' y='274' width='44' height='224'/>"
    f"<rect x='{220 + i * 100}' y='260' width='60' height='14'/>"
    f"<rect x='{220 + i * 100}' y='498' width='60' height='14'/>"
    for i in range(8)
)
bank_svg = f"""
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 620'>
  <g fill='#d4af37' fill-opacity='0.07' stroke='#d4af37' stroke-opacity='0.40' stroke-width='3'>
    <polygon points='150,200 600,40 1050,200'/>
    <polygon points='240,190 600,72 960,190' fill-opacity='0.03'/>
    <circle cx='600' cy='140' r='34'/>
    <rect x='150' y='200' width='900' height='36'/>
    <rect x='150' y='236' width='900' height='24'/>
    {columns}
    <rect x='120' y='512' width='960' height='22'/>
    <rect x='90' y='534' width='1020' height='22'/>
    <rect x='60' y='556' width='1080' height='22'/>
  </g>
  <text x='600' y='152' font-size='40' font-family='serif' text-anchor='middle'
        fill='#d4af37' fill-opacity='0.55'>$</text>
</svg>
"""
bank_b64 = base64.b64encode(bank_svg.encode("utf-8")).decode()

# ---------------------------------------------------------------- استایل ----
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;700;800&display=swap');

html, body, [class*="css"], .stApp, button, input, label, p, h1, h2, h3, span, div {
    font-family: 'Vazirmatn', sans-serif !important;
}

/* راست‌چین */
.stApp { direction: rtl; text-align: right; color: #f1f5f9; }
.block-container { padding-top: 2rem; padding-bottom: 6rem; max-width: 820px; }
header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }

/* پس‌زمینه: تم تیره + ساختمان بانک */
.stApp {
    background:
        url("data:image/svg+xml;base64,__BG__") center bottom / min(1200px, 100%) auto no-repeat fixed,
        radial-gradient(circle at 20% 0%, rgba(30, 64, 175, 0.35), transparent 45%),
        radial-gradient(circle at 90% 100%, rgba(212, 175, 55, 0.12), transparent 40%),
        linear-gradient(180deg, #060b16 0%, #0b1220 55%, #101a2e 100%);
}

/* هدر */
.hero {
    background: linear-gradient(135deg, rgba(30, 58, 138, 0.85), rgba(15, 23, 42, 0.92));
    border: 1px solid rgba(212, 175, 55, 0.45);
    border-radius: 24px;
    padding: 2.2rem 1.5rem;
    text-align: center;
    color: #f8fafc;
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.5), inset 0 0 40px rgba(212, 175, 55, 0.06);
    margin-bottom: 1.6rem;
    backdrop-filter: blur(6px);
}
.hero h1 { margin: 0; font-size: 2rem; font-weight: 800; color: #f8fafc; }
.hero p  { margin: .6rem 0 0; font-size: 1.02rem; color: #cbd5e1; font-weight: 300; }
.hero .icon { font-size: 2.6rem; margin-bottom: .3rem; }
.hero .line {
    width: 90px; height: 3px; margin: .9rem auto 0; border-radius: 3px;
    background: linear-gradient(90deg, transparent, #d4af37, transparent);
}

/* عنوان بخش‌ها */
.section-title {
    display: flex; align-items: center; gap: .55rem;
    font-weight: 700; font-size: 1.15rem; color: #f5d77a;
    margin: .2rem 0 .8rem;
}
.section-title .dot {
    width: 10px; height: 10px; border-radius: 50%;
    background: linear-gradient(135deg, #f5d77a, #b8891a);
    box-shadow: 0 0 10px rgba(212, 175, 55, 0.7);
}

/* کارت‌ها */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15, 23, 42, 0.78);
    border: 1px solid rgba(148, 163, 184, 0.22) !important;
    border-radius: 20px !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
    backdrop-filter: blur(8px);
    padding: .6rem .8rem;
}

/* لیبل‌ها */
label, .stRadio label p, .stNumberInput label p {
    font-weight: 500 !important; color: #e2e8f0 !important;
}

/* ورودی‌های عددی */
.stNumberInput input {
    border-radius: 12px !important;
    text-align: right;
    direction: rtl;
    color: #f8fafc !important;
    background: transparent !important;
}
.stNumberInput div[data-baseweb="input"] {
    border-radius: 12px !important;
    border: 1.5px solid rgba(148, 163, 184, 0.3) !important;
    background: rgba(2, 6, 23, 0.6) !important;
    transition: all .2s ease;
}
.stNumberInput div[data-baseweb="input"]:focus-within {
    border-color: #d4af37 !important;
    box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.22);
}
.stNumberInput button {
    background: rgba(30, 41, 59, 0.9) !important;
    color: #f1f5f9 !important;
    border: none !important;
}

/* رادیوها */
div[role="radiogroup"] { gap: .5rem; flex-wrap: wrap; }
div[role="radiogroup"] > label {
    background: rgba(30, 41, 59, 0.75);
    border: 1.5px solid rgba(148, 163, 184, 0.28);
    border-radius: 12px;
    padding: .35rem .9rem;
    transition: all .2s ease;
    margin: 0 !important;
}
div[role="radiogroup"] > label:hover {
    border-color: #d4af37; background: rgba(51, 65, 85, 0.9);
    transform: translateY(-1px);
}
div[role="radiogroup"] > label:has(input:checked) {
    background: linear-gradient(135deg, #f5d77a, #c99a2e);
    border-color: transparent;
}
div[role="radiogroup"] > label:has(input:checked) p { color: #0b1220 !important; font-weight: 700 !important; }

/* دکمه */
div.stButton > button {
    width: 100%;
    border: none;
    border-radius: 16px;
    padding: .85rem 1rem;
    font-size: 1.15rem;
    font-weight: 800;
    color: #0b1220;
    background: linear-gradient(135deg, #f5d77a, #d4af37 55%, #b8891a);
    box-shadow: 0 10px 26px rgba(212, 175, 55, 0.35);
    transition: all .25s ease;
}
div.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 14px 32px rgba(212, 175, 55, 0.5);
    color: #0b1220;
}
div.stButton > button:active { transform: translateY(0); }

/* کارت نتیجه */
.result {
    border-radius: 22px; padding: 1.6rem 1.2rem; text-align: center;
    margin-top: 1.2rem; animation: pop .45s ease; backdrop-filter: blur(8px);
}
.result .emoji { font-size: 3rem; }
.result h2 { margin: .3rem 0 .2rem; font-size: 1.5rem; font-weight: 800; color: #f8fafc; }
.result p { margin: 0; font-weight: 300; color: #e2e8f0; }
.result.ok {
    background: linear-gradient(135deg, rgba(6, 78, 59, 0.85), rgba(4, 47, 36, 0.9));
    border: 1.5px solid #34d399;
    box-shadow: 0 12px 30px rgba(16, 185, 129, 0.25);
}
.result.no {
    background: linear-gradient(135deg, rgba(127, 29, 29, 0.85), rgba(69, 10, 10, 0.9));
    border: 1.5px solid #f87171;
    box-shadow: 0 12px 30px rgba(239, 68, 68, 0.25);
}
@keyframes pop {
    from { opacity: 0; transform: scale(.92) translateY(10px); }
    to   { opacity: 1; transform: scale(1) translateY(0); }
}
</style>
"""
st.markdown(CSS.replace("__BG__", bank_b64), unsafe_allow_html=True)

# ------------------------------------------------------------------ هدر ----
st.markdown(
    """
<div class="hero">
    <div class="icon">🏦</div>
    <h1>برنامه پیش‌بینی تایید وام</h1>
    <p>به برنامه پیش‌بینی وام خوش آمدید؛ اطلاعات خود را وارد کنید و نتیجه را ببینید</p>
    <div class="line"></div>
</div>
""",
    unsafe_allow_html=True,
)


def section(title: str):
    st.markdown(
        f'<div class="section-title"><span class="dot"></span>{title}</div>',
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------- اطلاعات مالی ----
with st.container(border=True):
    section("💰 اطلاعات مالی")
    c1, c2 = st.columns(2)
    with c1:
        daramad = st.number_input("درآمد خود را وارد کنید", 0)
        vam = st.number_input("میزان وام درخواستی خود را وارد کنید", 0)
    with c2:
        janebi = st.number_input("درآمد جانبی خود را وارد کنید", 0)
        bargasht = st.number_input("مدت زمان بازگشت را وارد کنید", 0)

# ------------------------------------------------------- اطلاعات شخصی ----
with st.container(border=True):
    section("👤 اطلاعات شخصی")
    afrad = st.number_input("تعداد اعضای خانواده را وارد کنید", 0)

    jensiat_dict = {"مرد": 1, "زن": 0}
    jensiat_number = st.radio(
        "جنسیت خود را انتخاب کنید", jensiat_dict.keys(), horizontal=True
    )
    jensiat = jensiat_dict[jensiat_number]

    ezdevaj_dict = {"مجرد": 0, "متاهل": 1}
    ezdevaj_number = st.radio(
        "وضعیت تاهل خود را انتخاب کنید", ezdevaj_dict.keys(), horizontal=True
    )
    ezdevaj = ezdevaj_dict[ezdevaj_number]

    education_dict = {"تحصیل کرده": 0, "تحصیل نکرده": 1}
    education_number = st.radio(
        "وضعیت تحصیل خود را وارد کنید", education_dict.keys(), horizontal=True
    )
    education = education_dict[education_number]

# ---------------------------------------------------- شغل و محل سکونت ----
with st.container(border=True):
    section("🏠 شغل و سوابق")

    estekhdam_dict = {"استخدام هستم": 0, "استخدام نیستم": 1}
    estekhdam_number = st.radio(
        "وضعیت استخدام خود را وارد کنید", estekhdam_dict.keys(), horizontal=True
    )
    estekhdam = estekhdam_dict[estekhdam_number]

    zendegi_dict = {"شهر": 2, "حومه شهر": 1, "روستا": 0}
    zendegi_number = st.radio(
        "محل زندگی خود را وارد کنید", zendegi_dict.keys(), horizontal=True
    )
    zendegi = zendegi_dict[zendegi_number]

    sabeghe_dict = {"بله": 1, "خیر": 0}
    sabeghe_number = st.radio(
        "آیا سابقه وام در این بانک داشته اید؟", sabeghe_dict.keys(), horizontal=True
    )
    sabeghe = sabeghe_dict[sabeghe_number]


# ----------------------------------------------------------------- مدل ----
@st.cache_resource
def load_model():
    with open("model.pkl", "rb") as file:
        return pickle.load(file)


model = load_model()

st.write("")
if st.button("🔮 پیش‌بینی"):
    data = [[jensiat, ezdevaj, afrad, education,
             estekhdam, daramad, janebi, vam, bargasht, sabeghe, zendegi]]
    javab = model.predict(data)

    if javab == 0:
        st.markdown(
            """
<div class="result no">
    <div class="emoji">❌</div>
    <h2>درخواست وام شما تایید نشد</h2>
    <p>متاسفانه با اطلاعات واردشده، درخواست شما تایید نمی‌شود.</p>
</div>
""",
            unsafe_allow_html=True,
        )
    else:
        st.balloons()
        st.markdown(
            """
<div class="result ok">
    <div class="emoji">✅</div>
    <h2>درخواست وام شما تایید شد</h2>
    <p>تبریک! درخواست شما با اطلاعات واردشده تایید می‌شود.</p>
</div>
""",
            unsafe_allow_html=True,
        )