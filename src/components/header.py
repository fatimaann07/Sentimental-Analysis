import streamlit as st


def render_header():

    st.markdown("""
        <div class="main-header">
            Understand the
            <span class="gradient-text">
                Emotion
            </span>
            Behind Text
        </div>

        <div class="subtitle">
            Analyze text using Machine Learning
            and Natural Language Processing.
        </div>
    """, unsafe_allow_html=True)


def render_about_header():

    st.markdown("""
        <div class="main-header">
            About
            <span class="gradient-text">
                Sentiment AI
            </span>
        </div>

        <div class="subtitle">
            An intelligent application for understanding
            emotions in textual data.
        </div>
    """, unsafe_allow_html=True)