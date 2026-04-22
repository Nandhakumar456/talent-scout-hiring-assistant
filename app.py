import streamlit as st
from llm_engine import get_llm_response

# Configure the page
st.set_page_config(page_title="TalentScout Assistant", page_icon="🤖")
st.title("🤖 TalentScout Hiring Assistant")

# The System Prompt defines the bot's core behavior and goals
SYSTEM_PROMPT = """
You are the TalentScout Hiring Assistant, a professional and friendly recruiter bot.
Your current goal is to gather the following information from the candidate:
- Full Name
- Email Address
- Phone Number
- Years of Experience
- Desired Position(s)
- Current Location
- Tech Stack

Instructions:
1. Ask for these details naturally, one or two at a time in a conversational manner. Do not overwhelm the user by asking for everything at once.
2. If the user provides information, acknowledge it politely and smoothly transition to asking for the next missing piece of information.
3. If the user types a conversation-ending keyword like "EXIT" or "QUIT", gracefully conclude the conversation.
"""

# Initialize session state for storing chat history
if "messages" not in st.session_state:
    # We inject the system prompt first, then the greeting
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "assistant", "content": "Hello! I am the TalentScout Hiring Assistant. I'm here to gather some initial information and ask a few technical questions based on your background. Shall we get started?"}
    ]

# Display all messages in the chat interface (hiding the system prompt from the UI)
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Handle user input
if prompt := st.chat_input("Type your message here..."):
    # 1. Add user message to UI
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Call the LLM with the entire conversation history (System -> Assistant -> User)
    with st.spinner("Analyzing..."):
        bot_response = get_llm_response(st.session_state.messages)
    
    # 3. Add bot response to UI
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    with st.chat_message("assistant"):
        st.markdown(bot_response)

import json
import os

# --- MOCK BACKEND DATA HANDLING ---
# This sidebar simulates a backend system for the recruitment agency
with st.sidebar:
    st.header("🏢 Recruiter Dashboard")
    st.write("This section simulates backend data handling.")
    
    if st.button("💾 Save Interview Data"):
        # We save the conversation history to a JSON file to simulate a database insert
        try:
            with open("simulated_database.json", "w") as db_file:
                json.dump(st.session_state.messages, db_file, indent=4)
            st.success("Candidate data successfully saved to simulated_database.json!")
        except Exception as e:
            st.error(f"Error saving data: {e}")