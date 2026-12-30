import streamlit as st


def render_sidebar():

    with st.sidebar:

        st.markdown("""
            <h1 style="color:#a78bfa;">
                💬 Sentiment AI
            </h1>
            <p style="color:#94a3b8;">
                AI-powered text analysis
            </p>
        """, unsafe_allow_html=True)

        st.divider()

        st.markdown("### Navigation")

        page = st.radio(
            "Select Page",
            ["Home", "About Project"],
            label_visibility="collapsed"
        )

        st.divider()

        st.markdown("### Technology Stack")

        technologies = [
            "Python",
            "Natural Language Processing",
            "TF-IDF",
            "Logistic Regression",
            "Scikit-learn",
            "Streamlit"
        ]

        for technology in technologies:
            st.markdown(f"✓ {technology}")

        st.divider()

        st.caption("🚀 Version 1.0.0")

    return page