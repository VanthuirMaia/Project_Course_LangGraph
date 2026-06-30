import os
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv(), override=True)

from langchain.chat_models import init_chat_model

llm = init_chat_model("gpt-4o-mini", temperature=0.7)

response = llm.invoke("Hello, how are you?")
print(response.content)