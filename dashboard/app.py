import streamlit as st
import pandas as pd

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
# SESSION STATE
# ---------------------------------------------------------

if "stage" not in st.session_state:
    st.session_state.stage = 0

# ---------------------------------------------------------
# DEMO DATA
# ---------------------------------------------------------

stages = [
    {
        "name": "NORMAL",
        "machine": "RUNNING",
        "temperature": 180.0,
        "pressure": 5.0,
        "vibration": 0.20,
        "speed": 100,
        "cycle": 8.0,
        "risk": 4,
        "drift": "NO DRIFT",
        "status": "NORMAL",
        "recommendation": "Machine operating within normal conditions."
    },
    {
        "name": "EARLY DRIFT",
        "machine": "RUNNING",
        "temperature": 184.0,
        "pressure": 4.9,
        "vibration": 0.30,
        "speed": 104,
        "cycle": 8.5,
        "risk": 18,
        "drift": "DRIFT DETECTED",
        "status": "WARNING",
        "recommendation": "Early process drift detected. Monitor machine parameters."
    },
    {
        "name": "PROCESS DRIFT",
        "machine": "RUNNING",
        "temperature": 190.0,
        "pressure": 4.6,
        "vibration": 0.45,
        "speed": 108,
        "cycle": 9.2,
        "risk": 48,
        "drift": "DRIFT DETECTED",
        "status": "WARNING",
        "recommendation": "Inspect temperature, pressure and vibration."
    },
    {
        "name": "HIGH RISK",
        "machine": "ATTENTION",
        "temperature": 196.0,
        "pressure": 4.3,
        "vibration": 0.70,
        "speed": 114,
        "cycle": 10.5,
        "risk": 82,
        "drift": "DRIFT DETECTED",
        "status": "HIGH RISK",
        "recommendation": "Immediate machine inspection recommended."
    },
    {
        "name": "CORRECTED",
        "machine": "RUNNING",
        "temperature": 181.0,
        "pressure": 5.0,
        "vibration": 0.21,
        "speed": 100,
        "cycle": 8.1,
        "risk": 6,
        "drift": "NO DRIFT",
        "status": "NORMAL",
        "recommendation": "Machine corrected. Process has returned to stable conditions."
    }
]

current = stages[st.session_state.stage]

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

.parameter-name {
    color: #94a3b8;
    font-size: 14px;
}

.parameter-value {
    color: #f8fafc;
    font-size: 24px;
    font-weight: 700;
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
# SIDEBAR
# ---------------------------------------------------------

with st.sidebar:

    st.markdown("## ⚙️ Control Panel")

    st.write("### Demo Controls")

    if st.button("▶ Start Normal Production", use_container_width=True):
        st.session_state.stage = 0
        st.rerun()

    if st.button("⚠ Simulate Process Drift", use_container_width=True):
        if st.session_state.stage < 3:
            st.session_state.stage += 1
        st.rerun()

    if st.button("🔧 Correct Machine", use_container_width=True):
        st.session_state.stage = 4
        st.rerun()

    st.divider()

    st.markdown("### Production Info")

    st.write("**Machine:** PET Bottle Line 01")
    st.write("**Batch:** BATCH-2026-091")
    st.write("**Mode:** AI Monitoring")
    st.write("**Data Source:** Live Sensor Stream")

# ---------------------------------------------------------
# TOP STATUS CARDS
# ---------------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

# Machine Status
with col1:
    machine_icon = "🟢" if current["machine"] == "RUNNING" else "🟠"

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">MACHINE STATUS</div>
        <div class="metric-value">{machine_icon} {current["machine"]}</div>
    </div>
    """, unsafe_allow_html=True)

# Defect Risk
with col2:

    if current["risk"] < 30:
        risk_icon = "🟢"
    elif current["risk"] < 70:
        risk_icon = "🟡"
    else:
        risk_icon = "🔴"

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">DEFECT RISK</div>
        <div class="metric-value">{risk_icon} {current["risk"]}%</div>
    </div>
    """, unsafe_allow_html=True)

# Process Status
with col3:

    if current["status"] == "NORMAL":
        status_icon = "🟢"
    elif current["status"] == "WARNING":
        status_icon = "🟡"
    else:
        status_icon = "🔴"

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">PROCESS STATUS</div>
        <div class="metric-value">{status_icon} {current["status"]}</div>
    </div>
    """, unsafe_allow_html=True)

# Drift
with col4:

    drift_icon = "🟢" if current["drift"] == "NO DRIFT" else "🔴"

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">DRIFT DETECTION</div>
        <div class="metric-value">{drift_icon} {current["drift"]}</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# CURRENT PROCESS STAGE
# ---------------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    f'<div class="section-title">🔄 Current Process Stage: {current["name"]}</div>',
    unsafe_allow_html=True
)

progress_value = (st.session_state.stage + 1) / len(stages)

st.progress(progress_value)

# ---------------------------------------------------------
# LIVE PARAMETERS
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">📡 Live Machine Parameters</div>',
    unsafe_allow_html=True
)

p1, p2, p3, p4, p5 = st.columns(5)

with p1:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">🌡 Temperature</div>
        <div class="parameter-value">{current["temperature"]} °C</div>
    </div>
    """, unsafe_allow_html=True)

with p2:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">💨 Pressure</div>
        <div class="parameter-value">{current["pressure"]} bar</div>
    </div>
    """, unsafe_allow_html=True)

with p3:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">〰 Vibration</div>
        <div class="parameter-value">{current["vibration"]}</div>
    </div>
    """, unsafe_allow_html=True)

with p4:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">⚡ Machine Speed</div>
        <div class="parameter-value">{current["speed"]} RPM</div>
    </div>
    """, unsafe_allow_html=True)

with p5:
    st.markdown(f"""
    <div class="parameter-card">
        <div class="parameter-name">⏱ Cycle Time</div>
        <div class="parameter-value">{current["cycle"]} sec</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# AI ANALYSIS + RISK
# ---------------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

left, right = st.columns([1.2, 1])

# AI Prediction
with left:

    st.markdown(
        '<div class="section-title">🤖 AI Prediction & Recommendation</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
    <div class="ai-box">

    <h3 style="color:#38bdf8;">AI Analysis</h3>

    <p style="color:#cbd5e1;font-size:17px;">
    The AI continuously evaluates machine parameters to identify
    abnormal process behaviour before product defects occur.
    </p>

    <hr>

    <p style="color:#94a3b8;">Predicted Defect Risk</p>

    <h1 style="color:white;font-size:42px;">
    {current["risk"]}%
    </h1>

    <p style="color:#cbd5e1;">
    <b>Recommendation:</b><br>
    {current["recommendation"]}
    </p>

    </div>
    """, unsafe_allow_html=True)

# Risk meter
with right:

    st.markdown(
        '<div class="section-title">📊 Risk Assessment</div>',
        unsafe_allow_html=True
    )

    st.metric(
        "Current Defect Risk",
        f"{current['risk']}%",
        delta=f"{current['risk'] - stages[0]['risk']}% from normal"
    )

    st.progress(current["risk"] / 100)

    if current["risk"] < 30:
        st.success("LOW RISK — Process is stable.")

    elif current["risk"] < 70:
        st.warning("MEDIUM RISK — Process drift requires attention.")

    else:
        st.error("HIGH RISK — Immediate intervention recommended.")

# ---------------------------------------------------------
# PROCESS TREND
# ---------------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">📈 Process Health Trend</div>',
    unsafe_allow_html=True
)

trend_data = pd.DataFrame({
    "Stage": [
        "Normal",
        "Early Drift",
        "Process Drift",
        "High Risk",
        "Corrected"
    ],
    "Defect Risk (%)": [
        4,
        18,
        48,
        82,
        6
    ]
})

st.line_chart(
    trend_data.set_index("Stage"),
    height=300
)

# ---------------------------------------------------------
# EXPLANATION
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

<b>Monitor → Detect Drift → Predict Defect → Alert → Correct → Prevent</b>

<br><br>

The key advantage is that the system identifies abnormal machine
conditions <b>before a large batch becomes defective</b>.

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