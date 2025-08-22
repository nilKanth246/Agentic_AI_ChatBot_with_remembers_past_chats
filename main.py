import streamlit as st        
from backend import chatbot
from langchain_core.messages import HumanMessage    
import uuid


def generate_thread_id():
    tid = uuid.uuid4()
    return tid


def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    add_threads(st.session_state['thread_id'])
    st.session_state['message_histry'] = []


def add_threads(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append((thread_id))

def load_conv(thread_id):
    return chatbot.get_state(config={'configurable':{'thread_id':thread_id}}).values['messages']



if 'message_histry' not in st.session_state:
    st.session_state['message_histry'] = []
    
if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()
        
if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads']= []        

add_threads(st.session_state['thread_id'])
    
    
        
    
st.sidebar.title('LangGraph ChatBot')
if st.sidebar.button("New Chat"):
    reset_chat()

st.sidebar.header("Histroy")

for thread_id in st.session_state['chat_threads']:
    if st.sidebar.button(str(thread_id)):
        st.session_state['thread_id'] = thread_id
        msg = load_conv(thread_id)
        
        temp_msg = []
        for msg in msg:
            if isinstance(msg,HumanMessage):
                role='user'
            else:
                role='assistant'
            temp_msg.append({'role':role,'content':msg.content})

        st.session_state['message_histry'] = temp_msg

for msg in st.session_state['message_histry']:
    with st.chat_message(msg['role']):
        st.text(msg['content'])


user_input = st.chat_input('Type here')

if user_input:
    
    st.session_state['message_histry'].append({'role':'user','content':user_input})
    with st.chat_message('user'):
        st.text(user_input)
        
    
    
    CONFIG = {'configurable':{'thread_id':st.session_state['thread_id']}}

    with st.chat_message('assistant'):
        ai_msg = st.write_stream(
            
                message_chunk.content for message_chunk,metadata in chatbot.stream(
                
                {'messages':[HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode='messages'
            )
            
        )
    st.session_state['message_histry'].append({'role':'user','content':ai_msg})

        
  


