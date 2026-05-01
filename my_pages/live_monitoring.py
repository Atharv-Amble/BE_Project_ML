import streamlit as st
import matplotlib.pyplot as plt
import random
from streamlit_autorefresh import st_autorefresh

# 🔴 AUTO REFRESH (every 2 sec)
st_autorefresh(interval=2000, key="live_refresh")

# ------------------ CSS ------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #dff5ea, #c7e9d7);
}

.card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.title {
    font-size: 28px;
    font-weight: bold;
    color: #065f46;
}
</style>
""", unsafe_allow_html=True)


# ------------------ DUMMY DATA ------------------
def get_patient_data():
    return {
        "heart_rate": random.randint(80, 130),
        "spo2": random.randint(90, 100),
        "temp": round(random.uniform(36.5, 39.0), 1),
        "bp": random.randint(110, 150),
        "ecg": random.uniform(-1, 1)
    }


# ------------------ INIT SESSION STATE ------------------
def init_state():
    keys = ["hr_history", "spo2_history", "temp_history", "bp_history", "ecg_history"]

    for key in keys:
        if key not in st.session_state:
            st.session_state[key] = []


# ------------------ UPDATE HISTORY ------------------
def update_history(key, value, max_len=50):
    if key not in st.session_state:
        st.session_state[key] = []

    st.session_state[key].append(value)

    if len(st.session_state[key]) > max_len:
        st.session_state[key] = st.session_state[key][-max_len:]


# ------------------ GRAPH ------------------
def plot_history(title, data, ylabel):
    fig, ax = plt.subplots(figsize=(10, 3))

    ax.plot(data, linewidth=2)

    ax.set_title(title)
    ax.set_xlabel("Time")
    ax.set_ylabel(ylabel)

    # ✅ Grid for readability
    ax.grid(True)

    return fig


# ------------------ MAIN ------------------
def show():
    st.markdown('<div class="title">📟 Live ICU Monitoring</div>', unsafe_allow_html=True)

    # ✅ Initialize session state
    init_state()

    # ✅ Get data
    data = get_patient_data()

    # ✅ Update history
    update_history("hr_history", data["heart_rate"])
    update_history("spo2_history", data["spo2"])
    update_history("temp_history", data["temp"])
    update_history("bp_history", data["bp"])
    update_history("ecg_history", data["ecg"])

    # ------------------ TOP CARDS ------------------
    st.markdown("### 🚨 Critical Vitals")

    c1, c2, c3, c4 = st.columns(4)

    c1.markdown(f'<div class="card"><h4>❤️ HR</h4><h2>{data["heart_rate"]}</h2></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="card"><h4>🫁 SpO2</h4><h2>{data["spo2"]}</h2></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="card"><h4>🌡 Temp</h4><h2>{data["temp"]}</h2></div>', unsafe_allow_html=True)
    c4.markdown(f'<div class="card"><h4>🩸 BP</h4><h2>{data["bp"]}</h2></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ------------------ GRAPHS ------------------
    st.markdown("### 📊 Live Graphs")

    # ❤️ HR
    st.markdown('<div class="card">', unsafe_allow_html=True)
    if len(st.session_state["hr_history"]) > 1:
        st.pyplot(plot_history("❤️ Heart Rate", st.session_state["hr_history"], "BPM"))
    else:
        st.info("Collecting data...")
    st.markdown('</div>', unsafe_allow_html=True)

    # 🫁 SpO2
    st.markdown('<div class="card">', unsafe_allow_html=True)
    if len(st.session_state["spo2_history"]) > 1:
        st.pyplot(plot_history("🫁 SpO2", st.session_state["spo2_history"], "%"))
    else:
        st.info("Collecting data...")
    st.markdown('</div>', unsafe_allow_html=True)

    # 🌡 Temp
    st.markdown('<div class="card">', unsafe_allow_html=True)
    if len(st.session_state["temp_history"]) > 1:
        st.pyplot(plot_history("🌡 Temperature", st.session_state["temp_history"], "°C"))
    else:
        st.info("Collecting data...")
    st.markdown('</div>', unsafe_allow_html=True)

    # 🩸 BP
    st.markdown('<div class="card">', unsafe_allow_html=True)
    if len(st.session_state["bp_history"]) > 1:
        st.pyplot(plot_history("🩸 Blood Pressure", st.session_state["bp_history"], "mmHg"))
    else:
        st.info("Collecting data...")
    st.markdown('</div>', unsafe_allow_html=True)

    # 📉 ECG
    st.markdown('<div class="card">', unsafe_allow_html=True)
    if len(st.session_state["ecg_history"]) > 1:
        st.pyplot(plot_history("📉 ECG Signal", st.session_state["ecg_history"], "mV"))
    else:
        st.info("Collecting data...")
    st.markdown('</div>', unsafe_allow_html=True)

    # ------------------ ALERTS ------------------
    st.markdown("### 🚨 Alerts")

    if data["spo2"] < 92:
        st.error("Low Oxygen Level!")

    if data["heart_rate"] > 120:
        st.warning("High Heart Rate!")

    if data["temp"] > 38:
        st.error("Fever Detected!")

    if data["bp"] > 140:
        st.warning("High Blood Pressure!")