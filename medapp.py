import streamlit as st
import pandas as pd
import pickle

st.set_page_config(
    page_title="Medical Insurance Predictor",
    page_icon="💎",
    layout="wide",
)

with open("insurance_model.pkl", "rb") as f:
    model = pickle.load(f)

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

html, body, [class*="css"]{
    font-family: 'Inter', sans-serif;
}

.stApp{
background:
radial-gradient(circle at top left,#72d8ff 0%,transparent 28%),
radial-gradient(circle at top right,#ff8ec9 0%,transparent 25%),
radial-gradient(circle at bottom,#7d7dff 0%,transparent 30%),
linear-gradient(135deg,#07111d,#101d33,#07111d);
background-attachment:fixed;
}

.block-container{
padding-top:2rem;
padding-bottom:2rem;
}

.glass{
background:rgba(255,255,255,.12);
border:1px solid rgba(255,255,255,.25);
backdrop-filter:blur(24px);
-webkit-backdrop-filter:blur(24px);
border-radius:28px;
padding:35px;
box-shadow:
0 8px 32px rgba(0,0,0,.25),
inset 0 1px 1px rgba(255,255,255,.25);
}

.title{
font-size:52px;
font-weight:800;
color:white;
letter-spacing:-2px;
margin-bottom:5px;
}

.subtitle{
font-size:18px;
color:#d6d6d6;
margin-bottom:30px;
}

.result{
background:linear-gradient(135deg,#4facfe,#00f2fe);
padding:28px;
border-radius:25px;
text-align:center;
font-size:38px;
font-weight:700;
color:white;
margin-top:25px;
box-shadow:0 15px 40px rgba(0,0,0,.35);
animation:pop .5s ease;
}

.metriccard{
background:rgba(255,255,255,.10);
border-radius:20px;
padding:20px;
text-align:center;
backdrop-filter:blur(15px);
}

label{
font-weight:600!important;
}

.stSelectbox div[data-baseweb="select"]{
background:rgba(255,255,255,.15);
border-radius:15px;
}

.stNumberInput input{
background:rgba(255,255,255,.15)!important;
border-radius:15px;
}

.stButton>button{
width:100%;
height:60px;
border-radius:20px;
border:none;
font-size:20px;
font-weight:700;
background:linear-gradient(135deg,#4facfe,#00f2fe);
color:white;
transition:.3s;
}

.stButton>button:hover{
transform:scale(1.03);
box-shadow:0 12px 35px rgba(0,242,254,.45);
}

@keyframes pop{

0%{
transform:scale(.8);
opacity:0;
}

100%{
transform:scale(1);
opacity:1;
}

}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class='glass'>
<div class='title'>💎 Medical Insurance Predictor</div>
<div class='subtitle'>
Predict estimated medical insurance charges using Machine Learning
</div>
</div>
""", unsafe_allow_html=True)

st.write("")

left, right = st.columns([2,1])

with left:

    st.markdown("<div class='glass'>", unsafe_allow_html=True)

    age = st.number_input(
        "Age",
        18,
        100,
        25
    )

    sex = st.selectbox(
        "Gender",
        ["male","female"]
    )

    bmi = st.number_input(
        "BMI",
        10.0,
        60.0,
        26.5
    )

    children = st.number_input(
        "Children",
        0,
        10,
        0
    )

    smoker = st.selectbox(
        "Smoker",
        ["no","yes"]
    )

    region = st.selectbox(
        "Region",
        [
            "southwest",
            "southeast",
            "northwest",
            "northeast"
        ]
    )

    predict = st.button("Predict Insurance Cost")

    st.markdown("</div>", unsafe_allow_html=True)

with right:

    st.markdown("""
    <div class='glass'>

    <h2 style='color:white;'>About</h2>

    <p style='color:#dddddd;font-size:17px;'>

    This prediction is generated using a trained
    Random Forest Machine Learning model.

    </p>

    <hr>

    <div class='metriccard'>
    <h3 style='color:white;'>Model</h3>
    <h1 style='color:#7ce8ff;'>Random Forest</h1>
    </div>

    <br>

    <div class='metriccard'>
    <h3 style='color:white;'>Prediction</h3>
    <p style='color:#ddd;'>Medical Insurance Charges</p>
    </div>

    </div>
    """, unsafe_allow_html=True)

if predict:

    sample = pd.DataFrame({

        "age":[age],
        "sex":[sex],
        "bmi":[bmi],
        "children":[children],
        "smoker":[smoker],
        "region":[region]

    })

    prediction = model.predict(sample)[0]

    st.markdown(f"""
    <div class='result'>

    Estimated Insurance Cost

    <br><br>

    ${prediction:,.2f}

    </div>
    """, unsafe_allow_html=True)
