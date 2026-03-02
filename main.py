import streamlit as st
import requests
import time

# Streamlit-based frontend for the chat interface. The app sends user queries
# to the backend Flask server and displays streaming responses as they arrive.

# Streamed response emulator
# This generator splits the backend response into words and yields them with a
# short delay to emulate a typing/streaming effect in the UI.
def response_generator():
    # Build chat history for context if we have more than one message (first
    # message is typically the user prompt). The backend expects a list of
    # {role,content} dictionaries.
    chat_history = st.session_state.messages if len(st.session_state.messages) > 1 else []
    # Make a POST request to the local Flask server with the latest user query.
    response = requests.post("http://localhost:5000/query", json={
        "query": st.session_state.messages[-1]["content"],
        "chat_history": chat_history,
    })
    if response.status_code != 200:
        yield "Error: " + response.text
        return
    # Extract the generated text and stream it word-by-word.
    response_text = response.json()["response"]
    for word in response_text.split():
        yield word + " "
        time.sleep(0.05)

st.title("Simple chat")

# Initialize chat history storage in Streamlit session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# On every rerun, display past messages so the conversation persists.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# When the user enters a new prompt, update history and fetch a response.
if prompt := st.chat_input("What is up?"):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Show the user's message immediately
    with st.chat_message("user"):
        st.markdown(prompt)
    # Request and stream the assistant's response
    with st.chat_message("assistant"):
        response = st.write_stream(response_generator())
    # Store the assistant's response so it persists in future reruns
    st.session_state.messages.append({"role": "assistant", "content": response})
