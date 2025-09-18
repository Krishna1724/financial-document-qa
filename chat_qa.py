import streamlit as st
import ollama

def initialize_chat():
    if "messages" not in st.session_state:
        st.session_state.messages = []

def display_chat():
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

def chat_interface(financial_context: str):
    initialize_chat()

    # Add system message only once to prime the model
    if not any(m["role"] == "system" for m in st.session_state.messages):
        st.session_state.messages.insert(0, {
            "role": "system",
            "content": f"You are an assistant able to answer questions about the following financial data:\n{financial_context}"
        })

    display_chat()

    user_input = st.chat_input("Ask about the financial document...")

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})

        # Prepare messages for Ollama call
        ollama_messages = [
            {"role": "user" if m["role"] == "user" else "assistant" if m["role"] == "assistant" else "system",
             "content": m["content"]} for m in st.session_state.messages
        ]

        with st.spinner("Thinking..."):
            response = ollama.chat(model="mistral", messages=ollama_messages)
            ai_content = response['message']['content']

        st.session_state.messages.append({"role": "assistant", "content": ai_content})
        ############st.experimental_rerun()  # Refresh UI to show new messages
