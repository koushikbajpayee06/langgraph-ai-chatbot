import streamlit as st
from graph import chatbot
from langchain_core.messages import HumanMessage
import uuid

# **************Utility functions****************
def generate_thread_id():
    thread_id = uuid.uuid4()
    return thread_id

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    st.session_state['message_history'] = []

#st.session_state -> dict ->
# **************session setup*****************
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_thread_id()

st.sidebar.title('LangGraph Chatbot')

if st.sidebar.button('New Chat'):
    reset_chat()

st.sidebar.header("My Conversations")
# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

st.sidebar.text(st.session_state['thread_id'])
user_input = st.chat_input('Type here')

if user_input:
    # First add the message in message History    
    st.session_state['message_history'].append({"role":"user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    CONFIG = {"configurable": {"thread_id": st.session_state['thread_id']}} 
    with st.chat_message("assistant"):
        ai_message = st.write_stream(
            message_chunk.content
            for message_chunk, metadata in chatbot.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode="messages",
            )
            if message_chunk.content
        )
    # First add the message in message History
    st.session_state['message_history'].append({"role":"assistant", "content": ai_message}) 
        
    
