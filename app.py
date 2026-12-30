import streamlit as st

from src.styles import load_css

from src.components.sidebar import render_sidebar
from src.components.header import (
    render_header,
    render_about_header
)

from src.components.cards import render_info_cards
from src.components.analyzer import render_analyzer
from src.components.footer import render_footer


# Page Configuration

st.set_page_config(
    page_title="Sentiment AI",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Load CSS

load_css()


# Render Sidebar

page = render_sidebar()


# Home Page

if page == "Home":

    render_header()

    render_info_cards()

    st.write("")

    render_analyzer()


# About Page

elif page == "About Project":

    render_about_header()

    st.markdown("### 🎯 Project Objective")

    st.write("""
        Sentiment AI is a Machine Learning application
        that analyzes textual data and identifies its
        emotional tone.

        It classifies text into two categories:
        Positive and Negative.
    """)

    st.markdown("### ⚙️ How It Works")

    st.markdown("""
        1. User enters text.
        2. Text preprocessing cleans the input.
        3. TF-IDF converts text into numerical features.
        4. Logistic Regression predicts sentiment.
        5. Results are displayed to the user.
    """)

    st.markdown("### 🛠 Technologies Used")

    st.write("""
        Python, Pandas, NumPy, NLP, TF-IDF,
        Scikit-learn, Logistic Regression and Streamlit.
    """)


# Footer

render_footer()