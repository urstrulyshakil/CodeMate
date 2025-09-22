import sys
import os
import streamlit as st

# Add modules folder to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'modules'))

from code_analyzer import analyze_code
from doc_generator import generate_docs

st.set_page_config(page_title="CodeMate", layout="wide")
st.title("CodeMate")
st.write("Offline multi-language code analyzer & auto-doc generator (Python MVP)")

uploaded_file = st.file_uploader("Upload Python code file", type=["py"])

if uploaded_file:
    code = uploaded_file.read().decode("utf-8")
    st.subheader("Original Code")
    st.code(code)

    analysis_result = analyze_code(code)
    st.subheader("Analysis Result")
    st.json(analysis_result)

    doc_code = generate_docs(code)
    st.subheader("Auto-Generated Documentation")
    st.code(doc_code)

    st.download_button(
        label="Download Updated Code",
        data=doc_code,
        file_name=f"updated_{uploaded_file.name}",
        mime="text/plain"
    )