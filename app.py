# app.py
import streamlit as st
from query_engine import answer_question

st.set_page_config(page_title="Project Samarth - Q&A demo", layout="centered")
st.title("Project Samarth — Agri ↔ Climate Q&A Prototype (Demo)")

st.markdown("""
**Dataset sources:**  
- Ministry of Agriculture & Farmers Welfare: `Table_6.2_Status_of_farm_machinery_industries_in_India.csv`  
- India Meteorological Department (IMD): `seasonalFrequency_cd_Winter-1891-2021.csv`  
**Note:** Current CSVs are national/regional level (not state-level). See README for required datasets to enable state-wise answers.
""")

question = st.text_input("Ask a question (examples below):",
                         value="Compare rainfall between BOB and AS")
st.write("Examples: `Compare rainfall between BOB and AS`, `Top equipment`, `Trend of winter total`")

if st.button("Ask"):
    resp = answer_question(question)
    st.subheader("Answer")
    st.text(resp.get("text","No answer"))
    if resp.get("sources"):
        st.markdown("**Citations**")
        for s in resp['sources']:
            st.write("- " + s)
