from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")



llm = ChatOpenAI(
    base_url="https://openrouter.ai/api/v1",
    model="mistralai/mistral-7b-instruct",
    temperature=0.7
) 
st.title("Basic QA chatbot")
input_text=st.text_input("post your question here .Lets chat")


if input_text:
   

    response = llm.invoke(input_text)

    st.write("Answer: ",response.content)