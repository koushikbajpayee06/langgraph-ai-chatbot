from langgraph.graph import StateGraph, START, END
from nodes import chat_node
from state import ChatState
from langgraph.checkpoint.memory import MemorySaver

graph = StateGraph(ChatState)

graph.add_node("chat_node", chat_node)

graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)
checkPointer = MemorySaver()
chatbot = graph.compile(checkpointer=checkPointer)