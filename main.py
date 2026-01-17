import streamlit as st
from google import genai
import os
from dotenv import load_dotenv

#--------------------- API DO GEMINI PARA A IA ------------------------------------------------------
load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

if not GEMINI_API_KEY:
    st.error('Não foi encontrada a chave da API. Verifique a GEMINI_API_KEY no arquivo .env')
    st.stop()

modelo_ia = genai.Client(api_key=GEMINI_API_KEY)

#--------------------- Título da aba da aplicação ---------------------------------------------------
st.set_page_config(
    page_title="ChatBot com IA",
    page_icon="🤖",
)

#--------------------- Modificações visuais ---------------------------------------------------------
st.markdown(
    '''
     <style data-emotion="st-emotion-cache" data-s="">
        .st-emotion-cache-1r4qj8v {
            color-scheme: dark;
        }
    </style>
        ''', unsafe_allow_html=True
)

st.markdown(
    '''
     <style data-emotion="st-emotion-cache" data-s="">
        .st-emotion-cache-1r61a0z {
            background-image: linear-gradient(90deg, rgb(255 75 233), rgb(125 143 255));
        }
    </style>
        ''', unsafe_allow_html=True
)

st.markdown(
    '''
     <style data-emotion="st-emotion-cache" data-s="">
        .st-emotion-cache-4zpzjl {
            background-color: rgb(125 143 255);
        }
    </style>
        ''', unsafe_allow_html=True
)

st.markdown(
    '''
     <style data-emotion="st-emotion-cache" data-s="">
        .st-emotion-cache-jmw8un {
            background-color: rgb(255 75 233);
        }
    </style>
        ''', unsafe_allow_html=True
)

st.title('ChatBot com Inteligencia Artificial') #markdown

#------------------- Cria uma lista de mensagens (histórico) -----------------------------------------
if not 'lista_mensagens' in st.session_state:
    st.session_state['lista_mensagens'] = []

texto_usuario = st.chat_input('Digite sua mensagem')


for mensagem in st.session_state['lista_mensagens']:
    role = mensagem['role']
    content = mensagem['content']
    st.chat_message(role).write(content)


if texto_usuario:
    st.chat_message('user').write(texto_usuario)
    mensagem_usuario = {'role':'user', 'content': texto_usuario}
    st.session_state['lista_mensagens'].append(mensagem_usuario)
    
    #-------------- Configura o modelo de IA (Gemini) e direciona a ele o prompt do usuário ----------- 
    resposta_ia = modelo_ia.models.generate_content(
    model="gemini-2.5-flash",
    contents= texto_usuario)

    #--------------- Cria a visualização da resposta gerada pela IA -----------------------------------
    st.chat_message('assistant').write(resposta_ia.text)

    #--------------- Adiciona a mensagem da IA no "histórico" do chat ---------------------------------
    texto_resposta_ia = resposta_ia

    mensagem_ia = {'role':'assistant', 'content': texto_resposta_ia.parts[0].text}
    st.session_state['lista_mensagens'].append(mensagem_ia)