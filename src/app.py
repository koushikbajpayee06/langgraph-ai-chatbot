import streamlit as st
from graph import chatbot
from langchain_core.messages import HumanMessage

#st.session_state -> dict ->
CONFIG = {"configurable": {"thread_id": "thread-1"}}

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input('Type here')

if user_input:
    # First add the message in message History    
    st.session_state['message_history'].append({"role":"user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    response = chatbot.invoke({"messages": [HumanMessage(content=user_input)]}, config=CONFIG)
    ai_message = response["messages"][-1].content
    # First add the message in message History
    st.session_state['message_history'].append({"role":"assistant", "content": ai_message})
    with st.chat_message("assistant"):
        st.markdown(ai_message)
