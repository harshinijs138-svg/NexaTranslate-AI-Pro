import streamlit as st

def show():
    st.markdown("""
    <div class="main-card">
        <div class="badge">🚀 Premium AI SaaS</div>
        <h1 class="hero-title">NexaTranslate AI Pro</h1>
        <p class="small-muted">Breaking Language Barriers with Artificial Intelligence</p>
        <p>Translate text, voice, images, documents, travel phrases, and improve writing with AI-powered tools.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="metric-card"><h2>100+</h2><p>Languages</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><h2>{len(st.session_state.history)}</h2><p>Translations</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-card"><h2>AI</h2><p>Grammar + Tutor</p></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="metric-card"><h2>{len(st.session_state.favorites)}</h2><p>Favorites</p></div>', unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="glass-card">
        <h3>✨ Super Features</h3>
        <span class="badge">Real-time Translation</span>
        <span class="badge">Voice Audio</span>
        <span class="badge">OCR</span>
        <span class="badge">Document Translator</span>
        <span class="badge">Travel Assistant</span>
        <span class="badge">Learning Center</span>
    </div>
    """, unsafe_allow_html=True)
