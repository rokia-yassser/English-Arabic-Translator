import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/translate"

st.set_page_config(
    page_title="English → Arabic Translator",
    page_icon="🌍"
)

st.title("🌍 English → Arabic Translator")
st.write("Translate English text into Arabic.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Enter English text...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Translating..."):

            response = requests.post(
                API_URL,
                json={"text": user_input}
            )

            translation = response.json()["translation"]

            st.write(translation)

    st.session_state.messages.append({
        "role": "assistant",
        "content": translation
    })

st.sidebar.title("⚙️ Settings")
st.sidebar.write("Backend: FastAPI")
st.sidebar.write("Frontend: Streamlit")