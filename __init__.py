import streamlit as st
from utils.helpers import LANGUAGES, translate_text

def show():
    st.markdown('<h1 class="hero-title">Document Translator</h1>', unsafe_allow_html=True)
    file = st.file_uploader("Upload TXT file", type=["txt"])
    target = st.selectbox("Target language", list(LANGUAGES.keys()), index=1)

    if file:
        text = file.read().decode("utf-8", errors="ignore")
        st.text_area("Document Preview", text, height=180)
        if st.button("Translate Document", use_container_width=True):
            result = translate_text(text[:4500], "auto", LANGUAGES[target])
            st.success(result)
            st.download_button("Download translated document", result, "translated_document.txt")
