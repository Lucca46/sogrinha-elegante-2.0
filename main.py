# Título
# Input do chat
# a cada mensagem que o usuário enviar:
    # mostrar a mensagem do usuário
    # pegar a pergunta e enviar para uma IA responder
    # exibir a resposta da IA

# Sreamlit -> backend + frontend em python
# a IA que vamos usar: OpenAI (ChatGPT)

import streamlit as st
from openai import OpenAI

# instancia o cliente da OpenAI - configure sua chave de API via variável de ambiente
modelo_ia = OpenAI(api_key="coloque sua chave de API aqui")

# comando de execução:
# python -m streamlit run main.py
st.write("# Sogrinha Elegante 2.0")  # cabeçalho Markdown

# inicializa histórico de chat
if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = []

# entrada do usuário
texto_usuario = st.chat_input("Digite sua pergunta aqui...")

# renderiza histórico (adiciona prefixo somente na hora de exibir)
last_user_msg = None
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    if role == "user":
        st.chat_message("user").write(content)
        last_user_msg = content
    else:  # assistant
        # aplica prefixo conforme último texto do usuário, mas não altera o conteúdo armazenado
        prefix = ""
        if last_user_msg is not None:
            prefix = f"Olá Príncipe! Você me perguntou: {last_user_msg}\n"
        st.chat_message("assistant").write(f"{prefix}{content}")

# se o usuário enviou nova pergunta, consultar a IA
if texto_usuario:
    # exibe imediatamente a mensagem do usuário
    st.chat_message("user").write(texto_usuario)
    st.session_state["lista_mensagens"].append({"role": "user", "content": texto_usuario})

    # chamada à API da OpenAI
    resposta_ia = modelo_ia.chat.completions.create(
        model="gpt-4o",
        messages=st.session_state["lista_mensagens"],
    )

    # extrai o texto retornado pelo modelo
    texto_modelo = resposta_ia.choices[0].message.content

    # mostra resposta com prefixo exigido
    prefixo = f"Olá Príncipe! Você me perguntou: {texto_usuario}\n"
    st.chat_message("assistant").write(f"{prefixo}{texto_modelo}")

    # armazena apenas o conteúdo original (sem prefixo) no histórico
    st.session_state["lista_mensagens"].append({"role": "assistant", "content": texto_modelo})


