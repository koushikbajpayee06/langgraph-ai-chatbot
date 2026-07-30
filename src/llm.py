from langchain_openai import ChatOpenAI
from config import OPENAI_API_KEY

model = ChatOpenAI(api_key=OPENAI_API_KEY)