import streamlit as st
from src.predict import predict_sentiment
from src.preprocessing import clean_text


def render_analyzer():
  st.subheader("✨ Analyze Your Text")
  st.write("Enter a movie review, product review, or any other text below.")

  if "review_text" not in st.session_state:
    st.session_state.review_text = ""

  col1, col2 = st.columns(2)
  with col1:
    if st.button("😊 Positive Example", use_container_width=True):
      st.session_state.review_text = (
          "This movie was fantastic! The acting was brilliant and the story"
          " kept me hooked."
      )
  with col2:
    if st.button("😔 Negative Example", use_container_width=True):
      st.session_state.review_text = (
          "This movie was terrible. The acting was boring and disappointing."
      )

  user_input = st.text_area(
      "Your Text",
      value=st.session_state.review_text,
      height=150,
      placeholder="Type or paste a review here...",
  )
  st.session_state.review_text = user_input

  if st.button("🚀 Analyze Sentiment", use_container_width=True):
    if not user_input.strip():
      st.warning("Please enter some text to analyze.")
      return

    cleaned_text = clean_text(user_input)
    prediction, confidence = predict_sentiment(cleaned_text)

    st.divider()
    st.subheader("Analysis Result")

    if str(prediction).lower() == "positive":
      st.markdown(
          """<div class="result-card positive">
<h2>😊 Positive Sentiment</h2>
<p>Your text expresses a positive emotional tone.</p>
</div>""",
          unsafe_allow_html=True,
      )
    else:
      st.markdown(
          """<div class="result-card negative">
<h2>😔 Negative Sentiment</h2>
<p>Your text expresses a negative emotional tone.</p>
</div>""",
          unsafe_allow_html=True,
      )

    st.subheader("Prediction Confidence")
    st.progress(int(confidence))
    st.write(f"**{confidence:.2f}% confidence**")