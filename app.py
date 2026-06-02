import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
from utils.prompt_builder import (
load_persona_prompt,
build_conversation
)
from rag.retriever import retrieve_documents

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("GOOGLE_API_KEY not found in .env file")
    st.stop()

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("🧠 Geoffrey Hinton Digital Twin")
st.caption("Chat with an AI version of Geoffrey Hinton")

persona_prompt = load_persona_prompt()

if "messages" not in st.session_state:
    st.session_state.messages = []

for role, message in st.session_state.messages:
    with st.chat_message(role):
        st.write(message)

user_input = st.chat_input("Ask Geoffrey Hinton something...")

if user_input:

    with st.chat_message("user"):
        st.write(user_input)

    st.session_state.messages.append(("user", user_input))

    retrieved_docs = retrieve_documents(user_input)

    if retrieved_docs:
        context = "\n\n".join(
            [doc.page_content[:800] for doc in retrieved_docs[:3]]
        )
    
    else:
        context = "NO relevant context retrieved."
    
    recent_messages = st.session_state.messages[-6:]

    print("\n Retrieved Context:\n")
    print(context[:2000])
    conversation = build_conversation( 
        persona_prompt, 
        context, 
        recent_messages
    )

    try:
        response = model.generate_content(
            conversation,
            generation_config={
                "temperature": 0.7,
                "max_output_tokens": 3000,
            },
        )

        print("\n===== RESPONSE OBJECT =====")
        print(response)

        print("\n===== RESPONSE TEXT =====")
        print(response.text)

        answer = response.text

        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.messages.append(("assistant", answer))

    except Exception as e:
        st.error(f"Error: {e}")

