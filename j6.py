import streamlit as st
import pickle

st.title("برنامه پیش بینی تایید وام")
st.text("به برنامه پیش بینی وام خوش آمدید")

daramad = st.number_input("درآمد خود را وارد کنید",0)
janebi = st.number_input("درآمد جانبی خود را وارد کنید",0)
vam = st.number_input("میزان وام درخواستی خود را وارد کنید",0)
bargasht = st.number_input("مدت زمان بازگشت را وارد کنید",0)
afrad = st.number_input("تعداد اعضای خانواده را وارد کنید",0)

jensiat_dict = { "مرد":1, "زن":0}
jensiat_number = st.radio("جنسیت خود را انتخاب کنید",jensiat_dict.keys())
jensiat = jensiat_dict[jensiat_number]

ezdevaj_dict = { "مجرد":0, "متاهل":1}
ezdevaj_number = st.radio("وضعیت تاهل خود را انتخاب کنید",ezdevaj_dict.keys())
ezdevaj = ezdevaj_dict[ezdevaj_number]

education_dict = { "تحصیل کرده":0, "تحصیل نکرده":1}
education_number = st.radio("وضعیت تحصیل خود را وارد کنید",education_dict.keys())
education = education_dict[education_number]

estekhdam_dict = { "استخدام هستم":0, "استخدام نیستم":1}
estekhdam_number = st.radio("وضعیت استخدام خود را وارد کنید",estekhdam_dict.keys())
estekhdam = estekhdam_dict[estekhdam_number]

zendegi_dict = { "شهر":2, "حومه شهر":1, "روستا":0}
zendegi_number = st.radio("محل زندگی خود را وارد کنید",zendegi_dict.keys())
zendegi = zendegi_dict[zendegi_number]

sabeghe_dict = { "بله":1, "خیر":0}
sabeghe_number = st.radio("آیا سابقه وام در این بانک داشته اید؟",sabeghe_dict.keys())
sabeghe = sabeghe_dict[sabeghe_number]

with open("model.pkl","rb") as file:
    model = pickle.load(file)

if st.button("پیش بینی"):
    data = [[jensiat,ezdevaj,afrad,education,
             estekhdam,daramad,janebi,vam,bargasht,sabeghe,zendegi]]
    javab = model.predict(data)
    if javab==0:
        st.error("درخواست وام شما تایید نشد")
    else:
        st.success("درخواست وام شما تایید شد")
