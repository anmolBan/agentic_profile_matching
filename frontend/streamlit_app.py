import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/match"

st.title("AI Resume Matching Agent")

jd = st.text_area(
    "Paste Job Description"
)

if st.button("Find Candidates"):

    response = requests.post(
        API_URL,
        json={
            "job_description": jd
        }
    )

    result = response.json()

    st.subheader("Extracted Requirements")
    st.write(result["extracted_requirements"])

    st.subheader("Final Report")
    st.write(result["final_report"])