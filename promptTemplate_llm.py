from langchain_ollama import ChatOllama
from langchain_core.globals import set_debug
from langchain_core.prompts import PromptTemplate
import streamlit as st


set_debug(True)

# llm = ChatOllama(model="gemma:2b")
llm = ChatOllama(model="mistral:latest")
prompt_template = PromptTemplate(
                                input_variable=['country', 'no_of_paras', 'language'],
                                 template="""You are expert in traditional cuisines.
                                    You provide information about specific dish from specific country.
                                    Avoid answering about any fictional places. If the country is fictional or
                                    non-existent answer: I don't know. 
                                    Answer the Question: What is the traditional cuisine of {country}.
                                    Format your answer in {no_of_paras} and language {language}."""
                                )

st.title("Cuisines Information,")

country = st.text_input("What is your country? ")
no_of_paras = st.number_input("Number of Paras", min_value=1, max_value=6)
language = st.text_input("Language")

if country:
    response = llm.invoke(prompt_template.format(country=country,
                                                 no_of_paras = no_of_paras,
                                                 language=language))
    #print(response.content)
    st.write(response.content)

