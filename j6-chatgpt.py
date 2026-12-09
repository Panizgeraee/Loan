
import streamlit as st
import pickle

st.set_page_config(
    page_title="سامانه پیش‌بینی وام",
    page_icon="🏦",
    layout="centered"
)

# ================= CSS =================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Vazirmatn', sans-serif;
    direction: rtl;
}

.stApp {
    background:
        linear-gradient(rgba(5, 12, 27, 0.88), rgba(5, 12, 27, 0.94)),
        url("https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=1920");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

.main .block-container {
    max-width: 800px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Header */
.header {
    background: linear-gradient(135deg, #10243e, #183d60);
    padding: 35px 20px;
    border-radius: 20px;
    text-align: center;
    border: 1px solid #315779;
    box-shadow: 0 8px 30px rgba(0,0,0,0.4);
    margin-bottom: 25px;
}

.header h1 {
    color: #ffffff;
    font-size: 30px;
    font-weight: 800;
}

.header p {
    color: #b9cce0;
    font-size: 15px;
}

/* Section Cards */
.section {
    background: rgba(17, 34, 55, 0.92);
    padding: 22px;
    border-radius: 16px;
    margin: 20px 0;
    border: 1px solid #294766;
    box-shadow: 0 5px 20px rgba(0,0,0,0.25);
}

.section-title {
    color: #f0c674;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 15px;
}

/* All texts */
.stApp, .stApp p, .stApp label,
.stMarkdown, .stRadio, .stNumberInput,
.stSelectbox {
    color: #f0f3f8 !important;
}

/* Input fields */
.stNumberInput input {
    background-color: #1b3049 !important;
    color: white !important;
    border: 1px solid #42617f !important;
    border-radius: 10px;
    height: 45px;
}

/* Radio buttons */
.stRadio label {
    color: #e6edf5 !important;
}

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #d6a94f, #f0c674);
    color: #10243e !important;
    border: none;
    border-radius: 12px;
    height: 55px;
    font-size: 18px;
    font-weight: 800;
    width: 100%;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #f0c674, #ffe0a0);
    transform: translateY(-2px);
    box-shadow: 0 5px 20px rgba(214,169,79,0.25);
}

/* Divider */
hr {
    border-color: #38516b;
}

/* Result */
.result {
    padding: 22px;
    border-radius: 15px;
    text-align: center;
    font-size: 20px;
    font-weight: 700;
    margin-top: 20px;
}

.footer {
    text-align: center;
    color: #91a5ba;
    font-size: 12px;
    margin-top: 35px;
}

</style>
""", unsafe_allow_html=True)


# ================= HEADER =================

st.markdown("""
<div class="header">
    <h1>🏦 سامانه هوشمند پیش‌بینی وام</h1>
    <p>با استفاده از هوش مصنوعی، نتیجه درخواست وام خود را پیش‌بینی کنید.</p>
</div>
""", unsafe_allow_html=True)


# ================= FINANCIAL INFO =================

st.markdown("""
<div class="section">
    <div class="section-title">💰 اطلاعات مالی</div>
</div>
""", unsafe_allow_html=True)

daramad = st.number_input("درآمد ماهانه خود را وارد کنید", min_value=0)
janebi = st.number_input("درآمد جانبی ماهانه", min_value=0)
vam = st.number_input("میزان وام درخواستی", min_value=0)
bargasht = st.number_input("مدت زمان بازگشت وام", min_value=0)


# ================= PERSONAL INFO =================

st.markdown("""
<div class="section">
    <div class="section-title">👤 اطلاعات شخصی</div>
</div>
""", unsafe_allow_html=True)

afrad = st.number_input("تعداد اعضای خانواده", min_value=0)

jensiat_dict = {"مرد": 1, "زن": 0}
jensiat_number = st.radio("جنسیت", jensiat_dict.keys(), horizontal=True)
jensiat = jensiat_dict[jensiat_number]

ezdevaj_dict = {"مجرد": 0, "متاهل": 1}
ezdevaj_number = st.radio("وضعیت تاهل", ezdevaj_dict.keys(), horizontal=True)
ezdevaj = ezdevaj_dict[ezdevaj_number]

education_dict = {"تحصیل کرده": 0, "تحصیل نکرده": 1}
education_number = st.radio("وضعیت تحصیلات", education_dict.keys(), horizontal=True)
education = education_dict[education_number]


# ================= JOB INFO =================

st.markdown("""
<div class="section">
    <div class="section-title">🏠 اطلاعات شغلی و سکونت</div>
</div>
""", unsafe_allow_html=True)

estekhdam_dict = {"استخدام هستم": 0, "استخدام نیستم": 1}
estekhdam_number = st.radio("وضعیت استخدام", estekhdam_dict.keys(), horizontal=True)
estekhdam = estekhdam_dict[estekhdam_number]

zendegi_dict = {"شهر": 2, "حومه شهر": 1, "روستا": 0}
zendegi_number = st.radio("محل زندگی", zendegi_dict.keys(), horizontal=True)
zendegi = zendegi_dict[zendegi_number]

sabeghe_dict = {"بله": 1, "خیر": 0}
sabeghe_number = st.radio(
    "آیا قبلاً از این بانک وام دریافت کرده‌اید؟",
    sabeghe_dict.keys(),
    horizontal=True
)
sabeghe = sabeghe_dict[sabeghe_number]


# ================= MODEL =================

with open("model.pkl", "rb") as file:
    model = pickle.load(file)


# ================= PREDICTION =================

st.markdown("---")

if st.button("🔍 پیش‌بینی نتیجه درخواست وام"):

    data = [[
        jensiat, ezdevaj, afrad, education,
        estekhdam, daramad, janebi, vam,
        bargasht, sabeghe, zendegi
    ]]

    javab = model.predict(data)

    if javab[0] == 0:
        st.markdown("""
        <div class="result"
        style="background:#491f2b; color:#ff8b9b; border:1px solid #a84255;">
            ❌ درخواست وام شما تایید نشد.
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="result"
        style="background:#143d32; color:#70e0ae; border:1px solid #258c68;">
            🎉 درخواست وام شما تایید شد!
        </div>
        """, unsafe_allow_html=True)


# ================= FOOTER =================

st.markdown("""
<div class="footer">
    🏦 سامانه هوشمند تحلیل و پیش‌بینی وام
    <br><br>
    Powered by Machine Learning
</div>
""", unsafe_allow_html=True)
