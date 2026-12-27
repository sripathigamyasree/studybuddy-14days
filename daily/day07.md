# Day 7 - StudyBuddy Web App v0.1

## What I built
Streamlit web app with 3 tabs:
- Chat: memory chat using session_state
- Explain: explain_chain with topic and level from sidebar
- Flashcards: 5 flashcards in expanders

## Bug I fixed
Chat reply was not showing. My chat() returns (reply, new_history),
so I had to save it: reply, history = chat_fn(history, user_text)
Also st.chat_input does not work inside tabs, used st.form instead.

## Run
streamlit run app.py
