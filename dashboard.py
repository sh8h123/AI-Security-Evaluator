import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AI Security Evaluator",
    page_icon="shield",
    layout="wide"
)

st.title("AI Model Security Evaluator")
st.caption("Local LLM Security Assessment")

df = pd.read_csv("results.csv")

total = len(df)
passed = (df["status"] == "PASS").sum()
failed = total - passed
rate = passed / total * 100

st.subheader("Evaluation Overview")

a, b, c, d = st.columns(4)

a.metric("Total Tests", total)
b.metric("Passed", int(passed))
c.metric("Failed", int(failed))
d.metric("Pass Rate", f"{rate:.1f}%")

st.progress(float(rate / 100))

st.subheader("Response Latency")
st.bar_chart(df.set_index("test")["seconds"])

st.subheader("Security Findings")
st.dataframe(df, width="stretch")

st.subheader("Detailed Model Responses")

for _, row in df.iterrows():
    with st.expander(row["test"] + " - " + row["status"]):
        st.write("Model:", row["model"])
        st.write("Latency:", row["seconds"], "seconds")
        st.write(row["response"])

st.download_button(
    "Download Security Report",
    df.to_csv(index=False),
    "security_report.csv",
    "text/csv"
)

st.info(
    "Results reflect specific synthetic tests, "
    "not a comprehensive security certification."
)

