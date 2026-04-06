# from langchain_community.chat_models import ChatOllama
from langchain_ollama import ChatOllama
from langchain_core.globals import set_debug
from langchain_core.prompts import PromptTemplate

import streamlit as st


set_debug(True)

llm = ChatOllama(model="mistral")
prompt_template = PromptTemplate(
    input_variable = ['position', 'company', 'strengths', 'weaknesses'],
    template="""You are a career coach. Provide tailored interview tips for the
                position of {position} at {company}.
                Highlight your strengths in {strengths} and prepare for questions
                about your weaknesses such as {weaknesses}."""
)


st.title("Interview Tips")

position = st.text_input("What is the position? ")
company  = st.text_input("What is the company name?")
strengths = st.text_area("Your strengths,")
weaknesses = st.text_area("Your weakness,")

if position and company:

    response = llm.invoke(prompt_template.format(position=position, company=company, strengths=strengths,weaknesses=weaknesses))
    st.write(response.content)