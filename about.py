import streamlit as st
from PIL import Image
from utils.helpers import LANGUAGES, translate_text

def show():
    st.markdown('<h1 class="hero-title">Image OCR Translator</h1>', unsafe_allow_html=True)
    uploaded = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
    target = st.selectbox("Translate extracted text to", list(LANGUAGES.keys()), index=1)

    if uploaded:
        img = Image.open(uploaded)
        st.image(img, caption="Uploaded Image", use_container_width=True)
        st.warning("OCR needs Tesseract installed on deployment. For now, paste extracted text below if OCR fails.")
        manual = st.text_area("Paste extracted text here")
        if st.button("Translate Image Text"):
            st.success(translate_text(manual, "auto", LANGUAGES[target]))
