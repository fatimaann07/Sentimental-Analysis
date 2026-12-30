import streamlit as st


def load_css():

  st.markdown(
      """
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
    );

    .stApp {
        background: #0b1020;
        color: white;
        font-family: 'Inter', sans-serif;
    }

    section[data-testid="stSidebar"] {
        background: #11182b;
        border-right: 1px solid #26304a;
        color: white;
    }

    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] li,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] {
        color: white !important;
    }

    .main-header {
        font-size: 42px;
        font-weight: 800;
        margin-bottom: 10px;
        color: white;
    }

    .gradient-text {
        background: linear-gradient(90deg, #a78bfa, #38bdf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .subtitle {
        color: #94a3b8;
        font-size: 16px;
        margin-bottom: 30px;
    }

    .info-card {
        background: #151e33;
        border: 1px solid #293653;
        border-radius: 15px;
        padding: 22px;
        min-height: 120px;
    }

    .card-icon {
        font-size: 25px;
        margin-bottom: 10px;
    }

    .card-label {
        color: #94a3b8;
        font-size: 13px;
    }

    .card-value {
        font-size: 20px;
        font-weight: 700;
        margin-top: 8px;
        color: white;
    }

    .stTextArea label {
        color: white !important;
    }

    textarea {
        background: #151e33 !important;
        color: white !important;
        border: 1px solid #34415f !important;
        border-radius: 12px !important;
    }

    .stButton > button {
        background: linear-gradient(90deg, #7c3aed, #2563eb);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px;
        font-weight: 600;
    }

    .stButton > button:hover {
        border: 1px solid #a78bfa;
        color: white;
    }

    .result-positive {
        background: #102d29;
        border: 1px solid #16a34a;
        border-radius: 15px;
        padding: 20px;
    }

    .result-negative {
        background: #351a25;
        border: 1px solid #ef4444;
        border-radius: 15px;
        padding: 20px;
    }

    .footer {
        text-align: center;
        color: #64748b;
        padding: 35px;
        font-size: 13px;
    }

    </style>
    """,
      unsafe_allow_html=True,
  )