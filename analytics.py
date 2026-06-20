import streamlit as st

def simple_polish(text, tone):
    text = text.strip()
    if not text:
        return ""
    if tone == "Professional":
        return "Professional version: " + text[0].upper() + text[1:] + " Thank you for your time and consideration."
    if tone == "Friendly":
        return "Friendly version: " + text[0].upper() + text[1:] + " 😊"
    if tone == "Formal":
        return "Formal version: " + text[0].upper() + text[1:] + " I would appreciate your response."
    return "Improved version: " + text[0].upper() + text[1:]

def show():
    st.markdown('<h1 class="hero-title">AI Grammar Assistant</h1>', unsafe_allow_html=True)
    text = st.text_area("Paste your sentence", height=180)
    tone = st.selectbox("Choose tone", ["Professional", "Friendly", "Formal", "Casual"])
    if st.button("🧠 Improve Text", use_container_width=True):
        st.success(simple_polish(text, tone))
