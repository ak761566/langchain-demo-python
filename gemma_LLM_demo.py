# from langchain_community.chat_models import ChatOllama
from langchain_ollama import ChatOllama

llm = ChatOllama(model="gemma:2b")

question = input("What is your questions? ")
response = llm.invoke(question)

print(response.content)