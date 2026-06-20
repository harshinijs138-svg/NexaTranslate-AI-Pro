@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(124,58,237,0.35), transparent 30%),
        radial-gradient(circle at bottom right, rgba(6,182,212,0.25), transparent 35%),
        linear-gradient(135deg, #060814 0%, #111827 60%, #0f172a 100%);
    color: #f8fafc;
}

.main-card, .glass-card, .metric-card {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 22px;
    padding: 28px;
    box-shadow: 0 24px 80px rgba(0,0,0,0.28);
    backdrop-filter: blur(18px);
    transition: transform .25s ease, box-shadow .25s ease;
}

.main-card:hover, .glass-card:hover, .metric-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 28px 90px rgba(124,58,237,0.22);
}

.hero-title {
    font-size: 56px;
    font-weight: 900;
    background: linear-gradient(90deg,#a78bfa,#22d3ee,#f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: glow 4s ease-in-out infinite;
}

@keyframes glow {
    0%, 100% { filter: drop-shadow(0 0 8px rgba(167,139,250,.25)); }
    50% { filter: drop-shadow(0 0 22px rgba(34,211,238,.4)); }
}

.brand-card {
    padding: 18px;
    border-radius: 20px;
    background: linear-gradient(135deg, rgba(124,58,237,.25), rgba(6,182,212,.18));
    border: 1px solid rgba(255,255,255,.12);
    text-align: center;
    margin-bottom: 20px;
}

.brand-icon {
    font-size: 42px;
    animation: floaty 3s ease-in-out infinite;
}

@keyframes floaty {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-8px); }
}

.stButton > button {
    border-radius: 14px;
    border: none;
    background: linear-gradient(90deg, #7c3aed, #06b6d4);
    color: white;
    font-weight: 700;
    padding: 0.7rem 1.2rem;
}

textarea, input {
    border-radius: 14px !important;
}

.small-muted {
    color: #a7b0c5;
    font-size: 14px;
}

.badge {
    display: inline-block;
    padding: 8px 12px;
    border-radius: 999px;
    background: rgba(124,58,237,.18);
    border: 1px solid rgba(167,139,250,.3);
    margin: 4px;
    font-size: 13px;
}
