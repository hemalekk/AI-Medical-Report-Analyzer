import streamlit as st

from utils.extractor import extract_text
from utils.analyzer import (
    extract_values,
    generate_summary,
    explain_results
)

# -----------------------------
# PAGE SETTINGS
# -----------------------------
st.set_page_config(
    page_title="AI Medical Report Analyzer",
    page_icon="🧠",
    layout="wide"
)

# -----------------------------
# TITLE
# -----------------------------
st.title("🧠 AI Medical Report Analyzer")

st.markdown("""
Upload your medical report PDF and get:
- ✅ Auto detected values
- ✅ Health summary
- ✅ Simple AI explanation
- ✅ Patient friendly interpretation
""")

# -----------------------------
# FILE UPLOAD
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload your medical report (PDF)",
    type=["pdf"]
)

# -----------------------------
# PROCESS PDF
# -----------------------------
if uploaded_file is not None:

    # Save uploaded PDF
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    # Your poppler path
    poppler_path = r"C:\Users\hp\Downloads\Release-25.12.0\poppler-25.12.0\Library\bin"

    # Extract text
    text = extract_text("temp.pdf", poppler_path)

    # -----------------------------
    # SHOW EXTRACTED TEXT
    # -----------------------------
    st.subheader("📄 Extracted Report Text")

    st.text_area(
        "Raw Text",
        text,
        height=300
    )

    # -----------------------------
    # EXTRACT MEDICAL VALUES
    # -----------------------------
    values = extract_values(text)

    # -----------------------------
    # HEALTH SUMMARY
    # -----------------------------
    st.subheader("🩺 Health Summary")

    summary = generate_summary(values)

    if summary:
        for item in summary:
            st.success(item)

    else:
        st.warning("No medical parameters detected")

    # -----------------------------
    # AI EXPLANATION
    # -----------------------------
    st.subheader("🧠 AI Explanation")

    explanations = explain_results(values)

    if explanations:
        for exp in explanations:
            st.info(exp)

    else:
        st.info("No summary available")

    # -----------------------------
    # DETECTED VALUES
    # -----------------------------
    st.subheader("📊 Detected Medical Values")

    if values:

        for key, value in values.items():

            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown(f"### {key}")

            with col2:
                st.metric(label="", value=value)

    else:
        st.warning("No values detected")