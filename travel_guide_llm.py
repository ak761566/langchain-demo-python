from langchain_ollama import ChatOllama
from langchain_core.globals import set_debug
from langchain_core.prompts import PromptTemplate
import streamlit as st


set_debug(True)

# llm = ChatOllama(model="gemma:2b")
llm = ChatOllama(model="mistral:latest")
prompt_template = PromptTemplate(
                                input_variable=['city', 'month', 'language', 'budget'],
                                    template="""Welcome to the {city} travel guide!
                                    If you're visiting in {month}, here's what you can do:
                                    1. Must-visit attractions.
                                    2. Local cuisine you must try.
                                    3. Useful phrases in {language}.
                                    4. Tips for traveling on a {budget} budget.
                                    Enjoy your trip!"""
                                )

st.title("Travelling Guide,")

city = st.text_input("What is your destination city? ")
month = st.text_input("In which month you are travelling? ")
language = st.text_input("Language")
budget = st.selectbox("What is your budget?", ["low", "medium", "high"])

if city and month and language and budget:
    response = llm.invoke(prompt_template.format(city=city,
                                                 month=month,
                                                 language=language,
                                                 budget=budget))
    #print(response.content)
    st.write(response.content)

