import streamlit as st


def render_footer():
  st.markdown(
      """<div class="footer">
Built with Python, Machine Learning &amp; NLP<br><br>
Sentiment AI © 2026
</div>""",
      unsafe_allow_html=True,
  )