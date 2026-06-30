import os
from dotenv import load_dotenv, find_dotenv
load_dotenv(find_dotenv(), override=True)
###############################################################
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage

llm = init_chat_model("gpt-4o-mini")

system_message = SystemMessage(
    "Você é um assistente útil e amigável que responde às perguntas dos usuários de forma clara e concisa. \n\n"
    "Seu trabalho é fornecer informações precisas e relevantes, mantendo um tom educado e profissional. \n\n"
)

human_message = HumanMessage("Qual é a capital da França?")

messages = [system_message, human_message]


response = llm.invoke(messages)
print(response.content)





