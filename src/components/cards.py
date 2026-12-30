import streamlit as st


def render_info_cards():

  col1, col2, col3 = st.columns(3)

  cards = [
      {"label": "Analysis Type", "value": "Sentiment AI", "icon": "📊"},
      {
          "label": "Classification",
          "value": "Positive / Negative",
          "icon": "⚖️",
      },
      {"label": "Model", "value": "Logistic Regression", "icon": "⚙️"},
  ]

  columns = [col1, col2, col3]

  for column, card in zip(columns, cards):

    with column:

      st.markdown(
          f"""<div class="info-card">
<div class="card-icon">{card["icon"]}</div>
<div class="card-label">{card["label"]}</div>
<div class="card-value">{card["value"]}</div>
</div>""",
          unsafe_allow_html=True,
      )