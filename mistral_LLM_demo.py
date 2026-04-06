# from langchain_community.chat_models import ChatOllama
from langchain_ollama import ChatOllama
import streamlit as st

llm = ChatOllama(model="mistral")

st.title("Ask anything")

question = st.text_input("What is your questions? ")
response = llm.invoke(question)

st.write(response.content)