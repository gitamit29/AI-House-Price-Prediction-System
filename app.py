import streamlit as st
import requests
import math
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000/predict"
try:
    df = pd.read_csv("dataset/house_data.csv")
except:
    df = None

def format_indian_currency(amount):
    amount = float(amount)
    integer, decimal = f"{amount:.2f}".split(".")

    if len(integer) <= 3:
        return f"₹ {integer}.{decimal}"

    last3 = integer[-3:]
    remaining = integer[:-3]

    parts = []
    while len(remaining) > 2:
        parts.insert(0, remaining[-2:])
        remaining = remaining[:-2]

    if remaining:
        parts.insert(0, remaining)

    indian_number = ",".join(parts) + "," + last3

    return f"₹ {indian_number}.{decimal}"

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

st.markdown("""
<style>

/* ============================
   IMPORT FONT
=============================*/

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"]{
    font-family:'Poppins',sans-serif;
}

/* ============================
   BACKGROUND
=============================*/

.stApp{
    background:
        radial-gradient(circle at top left,#2563eb22,transparent 40%),
        radial-gradient(circle at bottom right,#9333ea22,transparent 40%),
        linear-gradient(135deg,#050816,#0B1120,#111827);
    color:white;
}

/* ============================
   MAIN CONTAINER
=============================*/

.block-container{
    max-width:1300px;
    padding-top:2rem;
    padding-bottom:2rem;
}

/* ============================
   TITLE
=============================*/

h1{
    text-align:center;
    font-size:48px;
    font-weight:800;
    color:white;
    letter-spacing:1px;
    margin-bottom:5px;
}

h2,h3{
    color:white;
}

p{
    color:#cbd5e1;
}

/* ============================
   METRIC CARDS
=============================*/

div[data-testid="metric-container"]{

    background:rgba(255,255,255,.06);

    backdrop-filter:blur(18px);

    border-radius:24px;

    border:1px solid rgba(255,255,255,.12);

    padding:25px;

    box-shadow:
        0px 10px 35px rgba(0,0,0,.35);

    transition:.35s ease;
}

div[data-testid="metric-container"]:hover{

    transform:
        translateY(-8px)
        scale(1.03);

    border:1px solid #3B82F6;

    box-shadow:
        0 15px 45px rgba(37,99,235,.40);

}

/* ============================
   BUTTON
=============================*/

.stButton>button{

    width:100%;

    height:65px;

    font-size:22px;

    font-weight:700;

    color:white;

    border:none;

    border-radius:18px;

    background:
        linear-gradient(90deg,#2563EB,#7C3AED);

    box-shadow:
        0 12px 30px rgba(59,130,246,.35);

    transition:.35s;
}

.stButton>button:hover{

    transform:
        translateY(-4px)
        scale(1.02);

    background:
        linear-gradient(90deg,#1D4ED8,#6D28D9);

    box-shadow:
        0 18px 40px rgba(59,130,246,.45);

}

/* ============================
   INPUTS
=============================*/

div[data-baseweb="input"]{

    border-radius:16px;

    overflow:hidden;

    border:1px solid rgba(255,255,255,.10);

}

div[data-baseweb="input"] input{

    background:#111827;

    color:white;

    font-size:17px;

}

/* ============================
   SLIDER
=============================*/

div[data-baseweb="slider"]{

    padding-top:20px;

}

/* ============================
   SUCCESS BOX
=============================*/

[data-testid="stAlert"]{

    border-radius:18px;

    border:none;

    font-size:18px;

}

/* ============================
   HORIZONTAL LINE
=============================*/

hr{

    border:1px solid rgba(255,255,255,.08);

}

/* ============================
   SIDEBAR
=============================*/

section[data-testid="stSidebar"]{

    background:#0F172A;

    border-right:1px solid rgba(255,255,255,.08);

}

/* ============================
   SCROLLBAR
=============================*/

::-webkit-scrollbar{

    width:10px;

}

::-webkit-scrollbar-thumb{

    background:#3B82F6;

    border-radius:10px;

}

::-webkit-scrollbar-track{

    background:#0B1120;

}

/* ============================
   ANIMATION
=============================*/

@keyframes fade{

    from{
        opacity:0;
        transform:translateY(20px);
    }

    to{
        opacity:1;
        transform:translateY(0px);
    }

}

.block-container{

    animation:fade .8s;

}

</style>
""", unsafe_allow_html=True)

st.title("🏠 AI House Price Prediction")
st.write("Fill the property details below and click **Predict**.")

st.divider()

col1, col2 = st.columns(2)

with col1:

    Area_Sq = st.number_input(
        "📐 Area (Sq.ft)",
        min_value=100,
        value=1500
    )

    Income = st.number_input(
        "💰 Annual Income (LPA)",
        min_value=1.0,
        value=10.0
    )

    Bedrooms = st.number_input(
        "🛏 Bedrooms",
        min_value=1,
        max_value=10,
        value=3
    )

    Bathrooms = st.number_input(
        "🚿 Bathrooms",
        min_value=1,
        max_value=10,
        value=2
    )

with col2:

    floors = st.number_input(
        "🏢 Floors",
        min_value=1,
        max_value=5,
        value=2
    )

    House_age = st.number_input(
        "🏡 House Age",
        min_value=0,
        max_value=50,
        value=5
    )

    location_score = st.slider(
        "📍 Location Score",
        1.0,
        10.0,
        8.0
    )

    Parking = st.number_input(
        "🚗 Parking",
        min_value=0,
        max_value=5,
        value=2
    )

st.divider()

if st.button("🔍 Predict House Price"):

    payload = {
        "Area_Sq": Area_Sq,
        "Income": Income,
        "Bedrooms": Bedrooms,
        "Bathrooms": Bathrooms,
        "floors": floors,
        "House_age": House_age,
        "location_score": location_score,
        "Parking": Parking
    }

    try:

        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:

            result = response.json()

            st.success("Prediction Successful ✅")

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                    "💰 Predicted Price",
                    format_indian_currency(result["predicted_price"])
                )

            with c2:
                st.metric(
                    "📉 Minimum Price",
                    format_indian_currency(result["price_range"]["min"])
                )

            with c3:
                st.metric(
                    "📈 Maximum Price",
                    format_indian_currency(result["price_range"]["max"])
                )

            st.divider()

            if result["category"] == "Luxury":
                st.success("🏆 Luxury House")

            elif result["category"] == "Premium":
                st.info("⭐ Premium House")

            elif result["category"] == "Medium Price":
                st.warning("🏠 Medium Price House")

            else:
                st.error("💵 Budget House")

            # ===================================
            # Loan & EMI Calculator
            # ===================================

            st.divider()
            st.subheader("🏦 Loan & EMI Calculator")

            loan_col1, loan_col2, loan_col3 = st.columns(3)

            with loan_col1:
                loan_percent = st.slider(
                    "Loan Percentage (%)",
                    40,
                    100,
                    80
                )

            with loan_col2:
                interest = st.slider(
                    "Interest Rate (%)",
                    5.0,
                    15.0,
                    8.5
                )

            with loan_col3:
                years = st.slider(
                    "Loan Tenure (Years)",
                    5,
                    30,
                    20
                )

            loan_amount = result["predicted_price"] * loan_percent / 100

            r = interest / (12 * 100)
            n = years * 12

            emi = (
                loan_amount * r * ((1 + r) ** n)
            ) / (
                ((1 + r) ** n) - 1
            )

            m1, m2, m3 = st.columns(3)

            with m1:
                st.metric(
                    "🏦 Loan Amount",
                    format_indian_currency(loan_amount)
                )

            with m2:
                st.metric(
                    "💳 Monthly EMI",
                    format_indian_currency(emi)
                )

            with m3:
                total_payment = emi * n

                st.metric(
                    "💰 Total Payment",
                    format_indian_currency(total_payment)
                )

            st.balloons()

        else:
            st.error(f"API Error : {response.status_code}")
            st.write(response.text)

    except requests.exceptions.ConnectionError:
        st.error("❌ FastAPI Server is not running.")