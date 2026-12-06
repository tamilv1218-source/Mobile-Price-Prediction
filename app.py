
import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("mobile_price_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Mobile Price Prediction",
    page_icon="📱",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f8ff;
}
.main-title {
    color: #174ea6;
    text-align: center;
    font-size: 36px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 16px;
}
.result-card {
    background-color: #e8f1ff;
    padding: 25px;
    border-radius: 12px;
    text-align: center;
    border: 1px solid #c5d9ff;
}
.result-card h2 {
    color: #174ea6;
}
.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<p class="main-title">📱 Mobile Price Prediction</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Machine Learning Based Mobile Price Classification</p>',
    unsafe_allow_html=True
)

st.divider()

st.info(
    "Enter your mobile phone specifications below "
    "to predict its price category."
)

# Input form
st.subheader("📋 Mobile Specifications")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🔋 Hardware & Performance")

        battery_power = st.number_input("Battery Power", 500, 2000, 1500)
        clock_speed = st.number_input("Clock Speed", 0.5, 3.0, 1.8)
        int_memory = st.number_input("Internal Memory (GB)", 2, 64, 32)
        mobile_wt = st.number_input("Mobile Weight", 80, 200, 150)
        n_cores = st.number_input("Number of Cores", 1, 8, 4)
        ram = st.number_input("RAM (MB)", 256, 4000, 2000)
        m_dep = st.number_input("Mobile Depth", 0.1, 1.0, 0.5)

    with col2:
        st.markdown("### 📷 Camera & Display")

        fc = st.number_input("Front Camera (MP)", 0, 19, 8)
        pc = st.number_input("Primary Camera (MP)", 0, 20, 13)
        px_height = st.number_input("Pixel Height", 0, 1960, 1000)
        px_width = st.number_input("Pixel Width", 500, 2000, 1500)
        sc_h = st.number_input("Screen Height", 5, 19, 12)
        sc_w = st.number_input("Screen Width", 0, 18, 7)
        talk_time = st.number_input("Talk Time", 2, 20, 15)

    st.markdown("### 📶 Connectivity & Features")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        blue = st.selectbox("Bluetooth", [0, 1])

    with c2:
        dual_sim = st.selectbox("Dual SIM", [0, 1])

    with c3:
        four_g = st.selectbox("4G", [0, 1])

    with c4:
        three_g = st.selectbox("3G", [0, 1])

    c5, c6 = st.columns(2)

    with c5:
        touch_screen = st.selectbox("Touch Screen", [0, 1])

    with c6:
        wifi = st.selectbox("WiFi", [0, 1])

    submit = st.form_submit_button(
        "🔍 Predict Price Range",
        use_container_width=True
    )

# Prediction
if submit:

    input_data = pd.DataFrame([{
        'battery_power': battery_power,
        'blue': blue,
        'clock_speed': clock_speed,
        'dual_sim': dual_sim,
        'fc': fc,
        'four_g': four_g,
        'int_memory': int_memory,
        'm_dep': m_dep,
        'mobile_wt': mobile_wt,
        'n_cores': n_cores,
        'pc': pc,
        'px_height': px_height,
        'px_width': px_width,
        'ram': ram,
        'sc_h': sc_h,
        'sc_w': sc_w,
        'talk_time': talk_time,
        'three_g': three_g,
        'touch_screen': touch_screen,
        'wifi': wifi
    }])

    input_data = input_data[X_train.columns] if False else input_data

    prediction = model.predict(input_data)

    price_ranges = {
        0: "Low Cost",
        1: "Medium Cost",
        2: "High Cost",
        3: "Very High Cost"
    }

    result = price_ranges[int(prediction[0])]

    st.divider()

    st.markdown("### 🎯 Prediction Result")

    st.markdown(
        f"""
        <div class="result-card">
            <h2>Predicted Mobile Price Range</h2>
            <h1>{result}</h1>
            <p>Prediction generated using Logistic Regression</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

st.markdown(
    "<center>Developed using Python | Scikit-learn | Streamlit</center>",
    unsafe_allow_html=True
)
