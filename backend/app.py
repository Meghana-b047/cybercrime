import streamlit as st
import pandas as pd

from cyber_system import CyberSecuritySystem
from data_generation_agent import DataAgent

# --- INIT SYSTEM ---
#system = CyberSecuritySystem()
st.write("App loaded successfully")

st.set_page_config(page_title="Cyber Crime AI System", layout="wide")

st.title("🚨 AI Cyber Crime Detection & Investigation System")

# --- SESSION STATE ---
if "df" not in st.session_state:
    st.session_state.df = None

if "result" not in st.session_state:
    st.session_state.result = None

# --- INPUT METHOD ---
option = st.radio(
    "Select Data Source:",
    ["Generate Fake Data", "Upload CSV"]
)

# =========================
# 🟢 GENERATE DATA
# =========================
if option == "Generate Fake Data":

    if st.button("⚡ Generate Fake Data"):
        agent = DataAgent()
        st.session_state.df = agent.run(200)
        st.session_state.result = None

        st.success("Fake data generated!")
        st.write(st.session_state.df.head())

# =========================
# 🔵 UPLOAD CSV
# =========================
elif option == "Upload CSV":

    uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

    if uploaded_file is not None:
        st.session_state.df = pd.read_csv(uploaded_file)
        st.session_state.result = None

        st.success("CSV uploaded successfully!")
        st.write(st.session_state.df.head())

# =========================
# 🚀 RUN FULL SYSTEM
# =========================
if st.session_state.df is not None:

    st.markdown("---")

    if st.button("🚀 Run Full Investigation"):

        with st.spinner("Running AI Investigation..."):

            result = system.run_pipeline(df=st.session_state.df)

            st.session_state.result = result

# =========================
# 📊 SHOW RESULTS
# =========================
if st.session_state.result is not None:

    result = st.session_state.result

    st.markdown("---")
    st.header("📊 Results")

    # --- ANOMALIES ---
    st.subheader("🚨 Detected Anomalies")
    anomalies = result["anomalies"]

    st.metric("Total Anomalies", len(anomalies))
    st.dataframe(anomalies.head(20))

    # download anomalies
    st.download_button(
        "⬇️ Download Anomalies CSV",
        anomalies.to_csv(index=False),
        file_name="anomalies.csv"
    )

    # --- CASE ANALYSIS ---
    st.subheader("🕵️ Case Analysis (RAG)")
    st.write(result["case_summary"])

    # --- FIR ---
    st.subheader("📄 Generated FIR")
    st.text_area("FIR Output", result["fir"], height=300)

    # download FIR
    st.download_button(
        "⬇️ Download FIR",
        result["fir"],
        file_name="FIR.txt"
    )