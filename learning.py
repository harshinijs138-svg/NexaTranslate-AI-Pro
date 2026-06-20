import streamlit as st
from utils.helpers import LANGUAGES, translate_text, create_audio

def show():
    st.markdown('<h1 class="hero-title">Voice Translator</h1>', unsafe_allow_html=True)
    st.info("Browser microphone support can vary. This stable version supports typing text and generating translated audio.")

    text = st.text_area("Speak-to-text fallback: type or paste your spoken text here", height=160)
    target = st.selectbox("Translate voice text to", list(LANGUAGES.keys()), index=1)

    if st.button("🎙️ Generate Voice Translation", use_container_width=True):
        result = translate_text(text, "auto", LANGUAGES[target])
        st.success(result)
        audio = create_audio(result, LANGUAGES[target])
        if audio:
            st.audio(audio)
            with open(audio, "rb") as f:
                st.download_button("Download Audio", f, file_name="translated_voice.mp3")
        else:
            st.warning("Audio not available for this language in this environment.")
