import streamlit as st
import pandas as pd
import joblib

# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Predictive Quality Monitoring",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# LOAD AI MODEL
# ---------------------------------------------------------

MODEL_PATH = "models/model.pkl"
model = joblib.load(MODEL_PATH)

# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: #0b1120;
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #38bdf8;
    margin-bottom: 0px;
}

.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 17px;
    margin-bottom: 25px;
}

.section-title {
    color: #e2e8f0;
    font-size: 23px;
    font-weight: 700;
    margin-top: 10px;
    margin-bottom: 15px;
}

.metric-card {
    background: #111c32;
    border: 1px solid #263653;
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    min-height: 130px;
}

.metric-label {
    color: #94a3b8;
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 10px;
}

.metric-value {
    color: #f8fafc;
    font-size: 25px;
    font-weight: 800;
}

.parameter-card {
    background: #111c32;
    border: 1px solid #263653;
    border-radius: 14px;
    padding: 18px;
    margin-bottom: 10px;
}

.ai-box {
    background: #111c32;
    border: 1px solid #263653;
    border-radius: 16px;
    padding: 22px;
}

.info-box {
    background: #172554;
    border-left: 5px solid #38bdf8;
    border-radius: 10px;
    padding: 18px;
    color: #e2e8f0;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------

st.markdown(
    '<div class="main-title">⚙️ PREDICTIVE QUALITY MONITORING</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-powered real-time manufacturing intelligence</div>',
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# SIDEBAR - MACHINE CONTROL
# ---------------------------------------------------------

with st.sidebar:

    st.markdown("## ⚙️ Control Panel")

    st.write("### Machine Parameters")

    temperature = st.slider(
        "🌡 Temperature (°C)",
        min_value=170.0,
        max_value=205.0,
        value=180.0,
        step=0.5
    )

    pressure = st.slider(
        "💨 Pressure (bar)",
        min_value=4.0,
        max_value=5.5,
        value=5.0,
        step=0.05
    )

    vibration = st.slider(
        "〰 Vibration",
        min_value=0.10,
        max_value=0.80,
        value=0.20,
        step=0.01
    )

    speed = st.slider(
        "⚡ Machine Speed (RPM)",
        min_value=90.0,
        max_value=120.0,
        value=100.0,
        step=1.0
    )

    cycle_time = st.slider(
        "⏱ Cycle Time (sec)",
        min_value=7.0,
        max_value=11.0,
        value=8.0,
        step=0.1
    )

    st.divider()

    st.markdown("### Production Info")

    st.write("**Machine:** PET Bottle Line 01")
    st.write("**Batch:** BATCH-2026-091")
    st.write("**Mode:** AI Monitoring")
    st.write("**Data Source:** Simulated Live Sensor Stream")

# ---------------------------------------------------------
# AI PREDICTION
# ---------------------------------------------------------

input_data = pd.DataFrame([{
    "temperature": temperature,
    "pressure": pressure,
    "vibration": vibration,
    "speed": speed,
    "cycle_time": cycle_time
}])

defect_probability = model.predict_proba(input_data)[0][1]
ai_risk = round(defect_probability * 100, 1)

# ---------------------------------------------------------
# AI STATUS
# ---------------------------------------------------------

if ai_risk < 30:

    ai_status = "NORMAL"
    ai_drift = "NO DRIFT"
    ai_recommendation = (
        "Machine operating within normal conditions."
    )

elif ai_risk < 70:

    ai_status = "WARNING"
    ai_drift = "DRIFT DETECTED"
    ai_recommendation = (
        "Process drift detected. Inspect machine parameters."
    )

else:

    ai_status = "HIGH RISK"
    ai_drift = "DRIFT DETECTED"
    ai_recommendation = (
        "Immediate machine inspection recommended."
    )

# ---------------------------------------------------------
# TOP STATUS CARDS
# ---------------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

# Machine Status
with col1:

    if ai_status == "HIGH RISK":
        machine_icon = "🟠"
        machine_text = "ATTENTION"
    else:
        machine_icon = "🟢"
        machine_text = "RUNNING"

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">MACHINE STATUS</div>
        <div class="metric-value">
            {machine_icon} {machine_text}
        </div>
    </div>
    """, unsafe_allow_html=True)

# Defect Risk
with col2:

    if ai_risk < 30:
        risk_icon = "🟢"
    elif ai_risk < 70:
        risk_icon = "🟡"
    else:
        risk_icon = "🔴"

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">AI DEFECT RISK</div>
        <div class="metric-value">
            {risk_icon} {ai_risk}%
        </div>
    </div>
    """, unsafe_allow_html=True)

# Process Status
with col3:

    if ai_status == "NORMAL":
        status_icon = "🟢"
    elif ai_status == "WARNING":
        status_icon = "🟡"
    else:
        status_icon = "🔴"

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">PROCESS STATUS</div>
        <div class="metric-value">
            {status_icon} {ai_status}
        </div>
    </div>
    """, unsafe_allow_html=True)

# Drift Detection
with col4:

    drift_icon = "🟢" if ai_drift == "NO DRIFT" else "🔴"

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">DRIFT DETECTION</div>
        <div class="metric-value">
            {drift_icon} {ai_drift}
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# LIVE MACHINE PARAMETERS
# ---------------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">📡 Live Machine Parameters</div>',
    unsafe_allow_html=True
)

p1, p2, p3, p4, p5 = st.columns(5)

with p1:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">🌡 Temperature</div>
        <div class="parameter-value">{temperature} °C</div>
    </div>
    """, unsafe_allow_html=True)

with p2:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">💨 Pressure</div>
        <div class="parameter-value">{pressure} bar</div>
    </div>
    """, unsafe_allow_html=True)

with p3:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">〰 Vibration</div>
        <div class="parameter-value">{vibration}</div>
    </div>
    """, unsafe_allow_html=True)

with p4:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">⚡ Machine Speed</div>
        <div class="parameter-value">{speed} RPM</div>
    </div>
    """, unsafe_allow_html=True)

with p5:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">⏱ Cycle Time</div>
        <div class="parameter-value">{cycle_time} sec</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# AI ANALYSIS
# ---------------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

left, right = st.columns([1.2, 1])

with left:

    st.markdown(
        '<div class="section-title">🤖 AI Prediction & Recommendation</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
    <div class="ai-box">

    <h3 style="color:#38bdf8;">AI Analysis</h3>

    <p style="color:#cbd5e1;font-size:17px;">
    The Random Forest AI model evaluates multiple machine
    parameters together to estimate the probability of a
    defective product.
    </p>

    <hr>

    <p style="color:#94a3b8;">Predicted Defect Risk</p>

    <h1 style="color:white;font-size:42px;">
    {ai_risk}%
    </h1>

    <p style="color:#cbd5e1;">
    <b>Status:</b> {ai_status}
    </p>

    <p style="color:#cbd5e1;">
    <b>Recommendation:</b><br>
    {ai_recommendation}
    </p>

    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# RISK ASSESSMENT
# ---------------------------------------------------------

with right:

    st.markdown(
        '<div class="section-title">📊 Risk Assessment</div>',
        unsafe_allow_html=True
    )

    st.metric(
        "Current AI Defect Risk",
        f"{ai_risk}%"
    )

    st.progress(ai_risk / 100)

    if ai_risk < 30:
        st.success("LOW RISK — Process is stable.")

    elif ai_risk < 70:
        st.warning(
            "MEDIUM RISK — Process drift requires attention."
        )

    else:
        st.error(
            "HIGH RISK — Immediate intervention recommended."
        )

# ---------------------------------------------------------
# PARAMETER SUMMARY
# ---------------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">📋 AI Input Summary</div>',
    unsafe_allow_html=True
)

summary = pd.DataFrame({
    "Parameter": [
        "Temperature",
        "Pressure",
        "Vibration",
        "Machine Speed",
        "Cycle Time"
    ],
    "Current Value": [
        f"{temperature} °C",
        f"{pressure} bar",
        f"{vibration}",
        f"{speed} RPM",
        f"{cycle_time} sec"
    ]
})

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

# ---------------------------------------------------------
# HOW THE SYSTEM WORKS
# ---------------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="info-box">

<b>💡 How our system prevents defects</b>

<br><br>

Traditional Quality Control:

<b>Produce → Inspect → Find Defect → Reject</b>

<br><br>

Our Predictive Quality System:

<b>Monitor → Analyze Parameters → Predict Defect Risk → Alert → Correct</b>

<br><br>

The AI model analyzes multiple machine parameters together
and identifies conditions associated with a higher probability
of defective production.

</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown(
    "<p style='text-align:center;color:#64748b;'>"
    "Predictive Quality Monitoring System • AI Manufacturing Intelligence"
    "</p>",
    unsafe_allow_html=True
)