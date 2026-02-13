import streamlit as st
import pdfplumber
import ollama

st.set_page_config(page_title="Contract Risk Analyzer")
st.title("📄 Contract Risk & Assessment Analyzer")

uploaded_file = st.file_uploader("Upload Contract Document", type=["txt", "pdf"])

def extract_text(file):
    if file.type == "application/pdf":
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
        return text
    else:
        return file.read().decode("utf-8")


if uploaded_file:
    contract_text = extract_text(uploaded_file)

    st.subheader("📑 Contract Preview")
    st.text_area("Contract Content", contract_text, height=200)

    if st.button("Analyze Risk"):

        if len(contract_text) > 15000:
            st.error("Contract too long. Please upload a shorter document.")
            st.stop()

        with st.spinner("Analyzing contract risks locally..."):

            prompt = f"""
You are a legal contract risk analyst.

Analyze the contract strictly in the following format:

## Legal Risks
- Bullet points

## Missing Clauses
- Bullet points

## High Risk Terms
- Bullet points

## Overall Risk Level
Give one word: Low / Medium / High
Explain briefly.

Contract:
{contract_text}
"""

            try:
                response = ollama.chat(
                    model="llama3",
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )

                st.subheader("⚠️ Risk Assessment Report")
                st.write(response["message"]["content"])

            except Exception as e:
                st.error(f"Error: {e}")
