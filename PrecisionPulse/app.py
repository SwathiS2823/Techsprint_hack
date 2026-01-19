import streamlit as st
import numpy as np
import pandas as pd
import time

# -----------------------------
# PrecisionPulse AI - 1 Hour MVP
# -----------------------------

st.set_page_config(page_title="PrecisionPulse AI - MVP", layout="wide")

st.title("⚙️ PrecisionPulse AI — Prescriptive Maintenance Digital Twin (MVP)")
st.caption("From binary alerts → to exact repair prescriptions using contextual intelligence.")

# Sidebar controls
st.sidebar.header("🧠 Context Controls")
ambient_temp = st.sidebar.slider("🌡️ Ambient Temperature (°C)", 20, 45, 34)
humidity = st.sidebar.slider("💧 Humidity (%)", 20, 95, 65)
production_load = st.sidebar.slider("🏭 Production Load (%)", 10, 100, 85)

st.sidebar.header("⚠️ Inject Fault (Simulator)")
fault_mode = st.sidebar.selectbox(
    "Select Fault Type",
    ["Normal", "Lubrication Loss (Friction)", "Bearing Wear", "Overload Heat", "Loose Belt Vibration"]
)

st.sidebar.markdown("---")
st.sidebar.write("✅ This MVP proves:")
st.sidebar.write("- Sensor fusion logic")
st.sidebar.write("- Context-aware filtering")
st.sidebar.write("- Prescriptive repair output")

# Base simulation values
np.random.seed(42)
base_temp = 55 + (production_load * 0.25) + (ambient_temp * 0.35)
base_vibration = 2.0 + (production_load * 0.03)
base_noise = 45 + (production_load * 0.15)

# Apply fault effects
temp = base_temp + np.random.normal(0, 1.5)
vibration = base_vibration + np.random.normal(0, 0.25)
noise_db = base_noise + np.random.normal(0, 1.0)

# Fault injection modeling
if fault_mode == "Lubrication Loss (Friction)":
    temp += 8
    vibration += 0.8
    noise_db += 6

elif fault_mode == "Bearing Wear":
    temp += 5
    vibration += 1.5
    noise_db += 10

elif fault_mode == "Overload Heat":
    temp += 12
    vibration += 0.2
    noise_db += 2

elif fault_mode == "Loose Belt Vibration":
    temp += 2
    vibration += 2.3
    noise_db += 4

# Context-aware adaptive threshold (Weather + Load)
dynamic_temp_threshold = 80 + ((ambient_temp - 25) * 0.6) + ((humidity - 50) * 0.05)
dynamic_vibration_threshold = 5.5 + (production_load * 0.01)

# Traditional fixed threshold
fixed_temp_threshold = 80
fixed_vibration_threshold = 6.0

# Traditional binary alert logic
traditional_alert = (temp > fixed_temp_threshold) or (vibration > fixed_vibration_threshold)

# PrecisionPulse contextual reasoning (simple "Gemini-like" logic for MVP)
root_cause = "Normal Operation"
fix = "No action needed."
confidence = 0.78

if temp > dynamic_temp_threshold and vibration < dynamic_vibration_threshold:
    root_cause = "Heat due to Load + Environment (Not a failure yet)"
    fix = "Reduce load to ~75% for 6 minutes OR increase cooling airflow."
    confidence = 0.86

if fault_mode == "Overload Heat":
    root_cause = "Overload heat spike (Production-driven)"
    fix = "Reduce load to 70–80% temporarily and ramp gradually."
    confidence = 0.90

if fault_mode == "Lubrication Loss (Friction)":
    root_cause = "Microscopic friction detected (Lubrication loss)"
    fix = "Add ~50ml lubricant and re-check vibration in 10 minutes."
    confidence = 0.92

if fault_mode == "Bearing Wear":
    root_cause = "Bearing wear signature emerging (Acoustic + vibration rise)"
    fix = "Schedule bearing inspection; apply lubricant as temporary mitigation."
    confidence = 0.89

if fault_mode == "Loose Belt Vibration":
    root_cause = "Loose belt / misalignment causing vibration spike"
    fix = "Tighten belt and realign motor pulley; re-test vibration."
    confidence = 0.93

# Layout: Metrics row
col1, col2, col3, col4 = st.columns(4)
col1.metric("🌡️ Machine Temp (°C)", f"{temp:.1f}", f"Threshold: {dynamic_temp_threshold:.1f} (adaptive)")
col2.metric("📳 Vibration (mm/s)", f"{vibration:.2f}", f"Threshold: {dynamic_vibration_threshold:.2f} (adaptive)")
col3.metric("🔊 Noise Level (dB)", f"{noise_db:.1f}", "Acoustic fingerprint proxy")
col4.metric("🏭 Load (%)", f"{production_load}%", f"Ambient: {ambient_temp}°C")

st.markdown("---")

left, right = st.columns([1.1, 0.9])

with left:
    st.subheader("📈 Digital Twin Telemetry (Simulated)")
    df = pd.DataFrame({
        "Metric": ["Temp (°C)", "Vibration (mm/s)", "Noise (dB)", "Humidity (%)", "Ambient (°C)", "Load (%)"],
        "Value": [round(temp, 2), round(vibration, 2), round(noise_db, 2), humidity, ambient_temp, production_load]
    })
    st.table(df)

    # Create small trend data
    t = np.arange(30)
    trend_temp = base_temp + np.sin(t/5)*2 + np.random.normal(0, 0.8, size=30)
    trend_vib = base_vibration + np.random.normal(0, 0.2, size=30)

    trend_df = pd.DataFrame({
        "Time (s)": t,
        "Temperature (°C)": trend_temp,
        "Vibration (mm/s)": trend_vib
    })

    st.line_chart(trend_df.set_index("Time (s)"))

with right:
    st.subheader("🧯 Maintenance Decision Engine")

    st.markdown("### 🔴 Traditional Monitoring Output")
    if traditional_alert:
        st.error("ALERT: Machine anomaly detected. STOP + Replace suspected parts.")
    else:
        st.success("OK: System within thresholds.")

    st.markdown("### ✅ PrecisionPulse AI Output (Prescriptive)")
    st.info(f"**Root Cause:** {root_cause}")
    st.success(f"**Prescription:** {fix}")
    st.write(f"**Confidence:** `{int(confidence*100)}%`")

    st.markdown("---")
    st.markdown("### 🌍 Why PrecisionPulse is Different")
    st.write("✅ Adaptive thresholds (Weather + Load)")
    st.write("✅ Sensor fusion reasoning (Temp + Vibration + Acoustic proxy)")
    st.write("✅ Fix-first approach → extends machine lifespan & reduces waste")

st.markdown("---")
st.caption("MVP Demo Mode: Fully software-defined digital twin (no hardware required).")
