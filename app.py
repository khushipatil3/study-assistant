import streamlit as st
st.set_page_config(page_title="Study Assistant", page_icon="📚", layout="wide")
st.title("📚 Student Study Assistant — Sprint 0")
st.caption("Upload a PDF or PPTX. (Processing comes in Sprint 1)")
uploaded = st.file_uploader("Upload file", type=["pdf","pptx"], accept_multiple_files=False)
if uploaded:
    st.success(f"Received: {uploaded.name}")
    st.write("Great! In Sprint 1 we will parse and summarize this.")
