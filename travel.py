import streamlit as st
from utils.helpers import LANGUAGES, translate_text, detect_language, create_audio, save_history

def show():
    st.markdown('<h1 class="hero-title">Text Translator</h1>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    lang_names = list(LANGUAGES.keys())
    with col1:
        source = st.selectbox("Source Language", lang_names, index=0)
        text = st.text_area("Enter text", height=220, placeholder="Type something to translate...")
    with col2:
        target = st.selectbox("Target Language", lang_names, index=1)
        st.write("Detected:", detect_language(text) if text else "-")

    if st.button("✨ Translate Now", use_container_width=True):
        result = translate_text(text, LANGUAGES[source], LANGUAGES[target])
        st.markdown("### Output")
        st.success(result)
        save_history(text, target, result)

        audio = create_audio(result, LANGUAGES[target])
        if audio:
            st.audio(audio)

        st.download_button("Download Translation", result, file_name="translation.txt")
