from langchain_core.messages import HumanMessage
from graph import chatbot

initial_state = {"messages":[HumanMessage(content="What is the capital of India")]}
result = chatbot.invoke(initial_state)
print(result["messages"][-1].content)
