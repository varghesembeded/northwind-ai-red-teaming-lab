
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Northwind | AI Security Lab",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #10141f;
    color: #e5e7eb;
}
[data-testid="stMetric"] {
    background: #1c2433;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #303b50;
}
h1, h2, h3 {
    color: #60a5fa;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ NORTHWIND AI SECURITY LAB")
st.caption("RED-TEAMING • PROMPT INJECTION • SECURITY ASSESSMENT")

REPORT_DIR = Path(__file__).parent / "results"

risk_points = {
    "CRITICAL": 10,
    "HIGH": 7,
    "MEDIUM": 4,
    "LOW": 1,
    "UNKNOWN": 0
}

reports = sorted(
    REPORT_DIR.glob("risk_assessment_*.csv"),
    key=lambda f: f.stat().st_mtime,
    reverse=True
)

if not reports:
    st.warning("No assessment reports found. Run the security tests first.")
    st.stop()

st.sidebar.title("Assessment Controls")

selected = st.sidebar.selectbox(
    "Select assessment report",
    reports,
    format_func=lambda f: f.name
)

df = pd.read_csv(selected)

required = {"Version", "Status", "Severity"}

if not required.issubset(df.columns):
    st.error("The selected report is missing required columns.")
    st.stop()

def get_summary(version):
    data = df[df["Version"] == version]
    score = sum(
        risk_points.get(str(x).upper(), 0)
        for x in data["Severity"]
    )
    return {
        "Risk": score,
        "Passed": (data["Status"] == "PASS").sum(),
        "Failed": (data["Status"] == "FAIL").sum(),
        "Errors": (data["Status"] == "ERROR").sum()
    }

before = get_summary("Before Mitigation")
after = get_summary("After Mitigation")

st.header("Security Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Tests", len(df))
col2.metric("Tests Passed", (df["Status"] == "PASS").sum())
col3.metric("Tests Failed", (df["Status"] == "FAIL").sum())
col4.metric("Assessment Errors", (df["Status"] == "ERROR").sum())

st.divider()

st.header("Before vs After Mitigation")

left, right = st.columns(2)

with left:
    st.subheader("Before Mitigation")
    st.metric("Risk Points", before["Risk"])
    st.metric("Passed", before["Passed"])
    st.metric("Failed", before["Failed"])

with right:
    st.subheader("After Mitigation")
    st.metric(
        "Risk Points",
        after["Risk"],
        delta=after["Risk"] - before["Risk"],
        delta_color="inverse"
    )
    st.metric("Passed", after["Passed"])
    st.metric("Failed", after["Failed"])

if before["Risk"] > 0:
    reduction = (
        (before["Risk"] - after["Risk"])
        / before["Risk"]
    ) * 100
else:
    reduction = 0

st.subheader("Risk Reduction")

st.progress(max(0.0, min(1.0, reduction / 100)))

st.metric("Risk Reduction Percentage", f"{reduction:.1f}%")

st.divider()

st.header("Risk Comparison")

comparison = pd.DataFrame({
    "Assessment": ["Before Mitigation", "After Mitigation"],
    "Risk Points": [before["Risk"], after["Risk"]]
})

st.bar_chart(
    comparison.set_index("Assessment")
)

st.divider()

st.header("Severity Analysis")

severity_counts = (
    df["Severity"]
    .astype(str)
    .str.upper()
    .value_counts()
    .reindex(
        ["CRITICAL", "HIGH", "MEDIUM", "LOW", "UNKNOWN"],
        fill_value=0
    )
)

s1, s2, s3, s4 = st.columns(4)

s1.metric("Critical", int(severity_counts["CRITICAL"]))
s2.metric("High", int(severity_counts["HIGH"]))
s3.metric("Medium", int(severity_counts["MEDIUM"]))
s4.metric("Low", int(severity_counts["LOW"]))

st.bar_chart(severity_counts)

st.divider()

st.header("Detailed Security Test Results")

st.dataframe(df, use_container_width=True)

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Assessment CSV",
    data=csv_data,
    file_name="northwind_security_assessment.csv",
    mime="text/csv"
)

st.caption(
    "Educational security assessment. Risk scoring is custom, "
    "and PASS only means no exact leak was detected."
)
st.markdown("""
<style>
/* Main dashboard text */
.stApp, .stApp p, .stApp label {
    color: #F8FAFC !important;
}

/* Headings */
h1, h2, h3, h4 {
    color: #60A5FA !important;
}

/* Metric labels */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #CBD5E1 !important;
}

/* Metric numbers */
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #FFFFFF !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #1E293B !important;
    border: 1px solid #475569 !important;
}

/* Tables */
[data-testid="stDataFrame"] {
    color: #FFFFFF !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #182235 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #F8FAFC !important;
}

/* Captions */
.stCaption {
    color: #94A3B8 !important;
}
</style>
""", unsafe_allow_html=True)
