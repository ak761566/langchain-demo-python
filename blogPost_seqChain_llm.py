from langchain_ollama import ChatOllama
from langchain_core.globals import set_debug
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st

set_debug(True)

llm = ChatOllama(model="llama3")

outline_prompt = PromptTemplate(input_variable=['topic'],
                            template="""You are a professional blogger.
                                     Create an outline for a blog post on the following topic: {topic}
                                     The outline should include:
                                         - Introduction
                                          - 3 main points with subpoints
                                           - Conclusion
                                   """
                            )

blog_prompt = PromptTemplate(input_variable=['outline'],
                               template="""You are a professional blogger.
                               Write an engaging introduction paragraph based on the following 
                               outline:{outline}
                               The introduction should hook the reader and provide a brief 
                                 overview of the topic.
                               """)

st.title("What is topic?")

first_chain = outline_prompt | llm | StrOutputParser() | (lambda outline: (st.write(outline), outline)[1])
second_chain = blog_prompt | llm
final_chain = first_chain | second_chain

topic = st.text_input("What is topic?")

if topic:
    response = final_chain.invoke({
        "topic" : topic
    })
    st.write(response.content)