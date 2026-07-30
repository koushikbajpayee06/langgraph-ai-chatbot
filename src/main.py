from langchain_core.messages import HumanMessage
from graph import chatbot

thread_id = "1"
while True:
    user_message = input("Type your message: ")
    if user_message.strip().lower() in ["exit","bye","quit"]:
        break
    config = {"configurable": {"thread_id": thread_id}}
    response = chatbot.invoke({"messages": [HumanMessage(content=user_message)]}, config=config)

    print("AI", response["messages"][-1].content)
