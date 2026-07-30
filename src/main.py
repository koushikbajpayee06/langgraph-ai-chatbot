from langchain_core.messages import HumanMessage
from graph import chatbot

while True:
    user_message = input("Type your message: ")
    if user_message.strip().lower() in ["exit","bye","quit"]:
        break
    response = chatbot.invoke({"messages": [HumanMessage(content=user_message)]})
    print("AI", response["messages"][-1].content)
