from langchain_ollama import ChatOllama
import streamlit as st
from langchain_core.globals import set_debug

set_debug(True)

st.title("Ask anything !")

llm = ChatOllama(model="mistral")
question = st.text_input("What do you want to know? ")
response = llm.invoke(question)

st.write(response.content)


# to run streamlit app, in terminal type command [streamlit run filename.py]