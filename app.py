import streamlit as st
from src.llm_service import GeminiService

# Page Config
st.set_page_config(page_title="PathFinder AI", page_icon="rocket")

# Title & Description
st.title("🚀 PathFinder: AI Career Advisor")
st.markdown("Ask about *resumes*, *interviews*, or *career paths*.")

# Initialize Backend Service
@st.cache_resource
def get_service():
    return GeminiService()

service = get_service()

# Initialize Session State for Chat History
if "chat_session" not in st.session_state:
    st.session_state.chat_session = service.start_chat()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input Handling
if prompt := st.chat_input("How can I improve my resume?"):
    # 1. Display User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Get Assistant Response (with Loading Indicator)
    with st.chat_message("assistant"):
        with st.spinner("Analyzing career path..."):
            try:
                # Send to Gemini
                response_text = service.get_response(st.session_state.chat_session, prompt)
                st.markdown(response_text)
                
                # Update History
                st.session_state.messages.append({"role": "assistant", "content": response_text})
            except Exception as e:
                st.error(f"An error occurred: {e}")