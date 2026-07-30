from state import ChatState
from llm import model

def chat_node(state:ChatState):
    conversation = state["messages"]
    response = model.invoke(conversation)
    return {"messages": [response]}