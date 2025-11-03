import streamlit as st 
from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq

from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage,AIMessage
from langchain_core.prompts import ChatPromptTemplate
import os 



## page config 
st.set_page_config(page_title="simple lancgaun chat bot  ")
st.markdown("learning Langchain bacics with groq ")

with st.sidebar:
    st.header("Setting")

    ##api key 
    api_key=st.text_input("Groq api key",type="password",help="get Free api key at console.groq.com ")

    #model selection 
    model_name=st.selectbox(
        "model",
        ["llama-3.1-8b-instant","gemma2-9b-it"]
    )


    #clearbutton 
    if st.button("clear chat"):
        st.session_state.messages=[]
        st.rerun()
    
## initilize chat history
if "messages" not in st.session_state:
    st.session_state.messages=[]


## initilize LLM
@st.cache_resource
def get_chain(api_key,model_name):
    if not api_key:
        return None
    
## initalize the Qroq model
llm = ChatGroq(
    groq_api_key=api_key,
    model_name=model_name,
    temperature=0.7,
    streaming=True
)



## create prompt template 
prompt =ChatPromptTemplate([
    ("system","you are a helpful assitant powered by groq answer the questions clearly and concisely"),
     ("user","{question}")
])

##create chain
chain= prompt|llm| StrOutputParser()

##get chain
chain=get_chain(api_key,model_name)

if not chain:
    st.warning("pls enter your api key in sodebar to satrt chatting ")
    st.markdown("[get your api key here](https://console.qroq.com)")

else :
    ##display the chat messages

    for message in  st.session_state.messages:
         with st.chat_message(message["role"]):
               st.write(message["content"])

     ##caht input 
    if question:= st.chat_input("ask anything"):

        st.session_state.message.append({"role":"user","content":question})
        with st.chat_message("user"):
            st.write(question)

    #generate response
    with st.chat_message("assistant"):
        message_placeholder=st.empty()
        full_response=""

        try :
            #stream response from groq 
            for chunk in chain.stream({"question":question}):
                full_response += chunk
                message_placeholder.markdown(full_response)
            

            ## add to history
            st.session_state.messages.append({"role":"assistant","content":full_response })

        except Exception as e :
            st.error(f"Erroe:{str(e)} " )



        


