import streamlit as st
from utils.helpers import LANGUAGES, translate_text

PHRASES = {
    "Airport": ["Where is the boarding gate?", "I need help with my luggage.", "Where is immigration?"],
    "Hotel": ["I have a booking.", "Can I get the Wi-Fi password?", "What time is checkout?"],
    "Restaurant": ["I am vegetarian.", "Can I see the menu?", "The food is delicious."],
    "Emergency": ["I need help.", "Please call the police.", "Where is the hospital?"],
}

def show():
    st.markdown('<h1 class="hero-title">Travel Assistant</h1>', unsafe_allow_html=True)
    category = st.selectbox("Situation", list(PHRASES.keys()))
    target = st.selectbox("Translate to", list(LANGUAGES.keys()), index=1)
    for phrase in PHRASES[category]:
        if st.button(phrase):
            st.success(translate_text(phrase, "en", LANGUAGES[target]))
