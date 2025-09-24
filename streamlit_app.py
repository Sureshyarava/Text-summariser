import streamlit as st
import requests
import json

BACKEND_URL = "http://localhost:5000/summarize"

st.title("Text Summarizer")

st.write("Upload a .txt or .json file to get a summary.")

uploaded_file = st.file_uploader("Choose a file", type=["txt", "json"])

summarize_btn = st.button("Summarize", disabled=uploaded_file is None)

if summarize_btn and uploaded_file is not None:
    files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
    try:
        response = requests.post(BACKEND_URL, files=files)
        if response.status_code == 200:
            summary = response.json().get("summary")
            st.success("Summary:")
            st.write(summary)
        else:
            error = response.json().get("error", "Unknown error")
            st.error(f"Error: {error}")
    except Exception as e:
        st.error(f"Failed to connect to backend: {str(e)}")
