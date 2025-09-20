# Título
#Input do chat
#A cada mensagem enviada:
    # Mostra a mensagem que o ususario enviou no chat
    # Enviar essa mensagem para a IA responder
    # Aparece na tela  a resposta da IA
# Vamos usar o streamlit.
import streamlit as st
from openai import OpenAI
modelo= OpenAI(api_key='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')

st.write('# Vanessa')

if not 'lista_mensagens' in st.session_state:
    st.session_state['lista_mensagens']=[]
#st.session_state= {'lista_mensagens': []}.append
#Exibindo o histórico de mensagens:
for mensagem in st.session_state['lista_mensagens']:
    role= mensagem['role']
    texto= mensagem['content']
    st.chat_message('role').write(texto)



msg_usuario=st.chat_input('Pergunte a Vanessa')
if msg_usuario:
    
    st.chat_message('user').write(msg_usuario)
    mensagem={'role':'user','content':msg_usuario}
    st.session_state['lista_mensagens'].append(mensagem)
    #Resposta da IA
    resposta_modelo= modelo.chat.completions.create(
        messages=st.session_state['lista_mensagens'],
          model='gpt-5'
          )
    print(resposta_modelo)
    resposta_ia= resposta_modelo.choices[0].message.content
    #Exibindo a resposta da IA na tela:
    st.chat_message('assistant').write(resposta_ia)
    mensagem_ia= {'role': 'assistant' , 'content': resposta_ia}
    st.session_state['lista_mensagens'].append(mensagem_ia)
    
    

