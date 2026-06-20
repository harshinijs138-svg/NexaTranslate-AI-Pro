import streamlit as st
from utils.helpers import translate_text, LANGUAGES

def show():
    st.markdown('<h1 class="hero-title">Learning Center</h1>', unsafe_allow_html=True)
    st.markdown('<div class="glass-card"><h3>Word of the Day</h3><h2>Inspire</h2><p>To encourage someone to do something creative or meaningful.</p></div>', unsafe_allow_html=True)
    target = st.selectbox("Learn this word in", list(LANGUAGES.keys()), index=1)
    if st.button("Translate Word"):
        st.success(translate_text("Inspire", "en", LANGUAGES[target]))

    st.subheader("Mini Quiz")
    ans = st.radio("What does 'Translate' mean?", ["To convert language", "To delete text", "To draw image"])
    if st.button("Check Answer"):
        st.success("Correct!" if ans == "To convert language" else "Try again!")
