import streamlit as st
from chains import explain_chain, make_flashcards,summarise_docs
from loaders import load_all_notes
from chat import new_history, chat as chat_fn

st.set_page_config(page_title="StudyBuddy", page_icon="📚")
st.title("📚 StudyBuddy v0.2")
st.caption("Chat with memory, explain any topic, and make flashcards.")

with st.sidebar:
    st.header("Settings")
    topic = st.text_input("Topic", value="Photosynthesis")
    level = st.selectbox("Level", ["school", "college"])
    if st.button("Clear Chat"):
        st.session_state.history = new_history()
        st.rerun()

tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat", "📖 Explain", "🃏 Flashcards","📄Summarise"])

with tab1:
    if "history" not in st.session_state:
        st.session_state.history = new_history()
    for msg in st.session_state.history[1:]:
        role = "user" if msg.type == "human" else "assistant"
        with st.chat_message(role):
            st.write(msg.content)
    with st.form("chat_form", clear_on_submit=True):
        user_text = st.text_input("Ask StudyBuddy...")
        sent = st.form_submit_button("Send")
    if sent and user_text and user_text.strip():
        with st.spinner("Thinking..."):
             reply, st.session_state.history = chat_fn(st.session_state.history, user_text)
        st.rerun()

with tab2:
    st.write(f"Topic: **{topic}** | Level: **{level}**")
    if st.button("Explain Topic"):
        if not topic.strip():
            st.warning("Please enter a topic in sidebar.")
        else:
            with st.spinner("Explaining..."):
                result = explain_chain.invoke({"topic": topic, "level": level})
            st.write(result)

with tab3:
    st.write(f"Make 5 flashcards for: **{topic}**")
    if st.button("Make Flashcards"):
        if not topic.strip():
            st.warning("Please enter a topic in sidebar.")
        else:
            with st.spinner("Making flashcards..."):
                result = make_flashcards(topic)
            cards = getattr(result, "cards", result)
            for i, card in enumerate(cards, 1):
                front = getattr(card, "front", getattr(card, "question", ""))
                back = getattr(card, "back", getattr(card, "answer", ""))
                with st.expander(f"Card {i}: {front}"):
                    st.write(back)
with tab4:
    st.write("Summarise my Photosynthesis PDF notes from data folder.")
    if st.button("Summarise my notes"):
        with st.spinner("Reading PDF and summarising..."):
            docs = load_all_notes()
            st.write(f"Loaded {len(docs)} pages")
            summary = summarise_docs(docs)
            st.markdown(summary)
from rag import ask_notes

question = st.text_input("Ask my notes")

if st.button("Ask") and question:
    answer, sources = ask_notes(question)
    st.write(answer)
    with st.expander("Sources"):
        for s in sources:
            st.write(s)