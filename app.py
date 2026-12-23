import streamlit as st

import config
from llm import ask_llm
from rag import search

st.set_page_config(page_title="University Help Desk", page_icon="🎓")
st.title("🎓 University Help Desk")
st.caption("Student project. Some rules are sample text, so confirm "
           "important matters with the university.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    st.chat_message(m["role"]).markdown(m["content"])

question = st.chat_input("Type your question", max_chars=500)

if question:
    st.chat_message("user").markdown(question)
    try:
        with st.spinner("Searching the documents..."):
            found = search(question)
            text = ask_llm(question, found) if found else config.NOT_FOUND
        if config.NOT_FOUND in text or not found:
            sources = "none"
        else:
            sources = ", ".join(sorted({c["source"] for c in found}))
        text += f"\n\n*Source: {sources}*"
    except Exception as e:
        print("Error:", e)
        text = "Sorry, something went wrong. Please try again."
    st.chat_message("assistant").markdown(text)
    st.session_state.messages += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": text},
    ]
