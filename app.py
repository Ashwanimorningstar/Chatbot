import streamlit as st
import google.generativeai as gi

# Page config
st.set_page_config(
    page_title="Ashwaniiiii's GPT",
    page_icon="👺"
)

# Configure Gemini API
gi.configure(api_key=st.secrets["GOOGLE_API_KEY"])

# Load model
model = gi.GenerativeModel("gemini-2.5-flash")

# Title
st.title("Ashwaniiiii's GPT")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
prompt = st.chat_input("Enter message")

# If user sends message
if prompt:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Display user message
    with st.chat_message("user"):
        st.write(prompt)

    # Assistant response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = model.generate_content(prompt)

            ai_response = response.text

            st.write(ai_response)

    # Store assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response
    })