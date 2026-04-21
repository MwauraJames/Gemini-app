import streamlit as st
import os
import google.generativeai as genai

# 1. Initialize the Gemini Client
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

# 2. Set the System Prompt natively in the model
model = genai.GenerativeModel(
    model_name="gemini-3-flash-preview",
    system_instruction="You are a helpful coding assistant. Keep answers brief."
)

st.title("My Gemini AI Assistant")

# 3. Initialize memory (Notice the system prompt is no longer here)
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

# 4. Draw past messages to the screen
for message in st.session_state.conversation_history:
    # Streamlit requires the UI icon to be named 'assistant', but Gemini's backend uses 'model'
    role_icon = "assistant" if message["role"] == "model" else "user"
    with st.chat_message(role_icon):
        st.markdown(message["parts"][0]) 

# 5. Handle new user input
if user_text := st.chat_input("Type your message here..."):
    
    with st.chat_message("user"):
        st.markdown(user_text)
        
    # Append user message using Gemini's "parts" format
    st.session_state.conversation_history.append({"role": "user", "parts": [user_text]})

    # Call the Gemini API passing the entire history
    response = model.generate_content(st.session_state.conversation_history)
    ai_reply = response.text

    with st.chat_message("assistant"):
        st.markdown(ai_reply)

    # Append AI message using Gemini's "model" and "parts" format
    st.session_state.conversation_history.append({"role": "model", "parts": [ai_reply]})