# Projeto de IA Conversacional com Streamlit e OpenAI

Uma aplicação web simples que permite conversar com um modelo de IA (ChatGPT) usando Python, Streamlit e a API da OpenAI.

## Descrição

O objetivo desta aplicação é demonstrar uma inteligência artificial conversacional construída com Python. A interface é criada com Streamlit e as respostas são geradas pela API da OpenAI. O usuário digita perguntas em um chat e recebe respostas personalizadas do modelo, exibidas com um prefixo especial.

## Tecnologias Utilizadas

- **Python** – Linguagem principal usada na lógica do aplicativo.
- **Streamlit** – Framework para criar interfaces web interativas de forma rápida e simples, sem sair do ambiente Python.
- **OpenAI API** – Serviço que fornece os modelos de linguagem (como o GPT‑4) que geram as respostas da IA.
- **Git / GitHub** – Controle de versão e hospedagem do código, permitindo colaboração e publicação do projeto.

## Funcionalidades do Projeto

- Interface web responsiva usando o Streamlit para exibir um chat.
- Envio de mensagens do usuário para a API da OpenAI.
- Recebimento de respostas geradas pelo modelo e exibição no chat.
- Sistema de histórico de conversas mantido em `st.session_state`.
- Personalização das respostas: um prefixo "Olá Príncipe! Você me perguntou..." é adicionado na renderização.

## O que Aprendi com Este Projeto

Durante o desenvolvimento, foram adquiridos diversos conhecimentos práticos:

- Como integrar um aplicativo Python com APIs externas (OpenAI neste caso).
- Uso do Streamlit para montar rapidamente uma interface web interativa.
- Estruturação de um pequeno projeto de inteligência artificial.
- Manipulação de entradas do usuário e manutenção de estado entre requisições.
- Organização de código e recursos para publicação em um repositório no GitHub.

## Como Executar o Projeto

1. **Instalar dependências** (crie um `requirements.txt` com as bibliotecas necessárias, por exemplo `streamlit` e `openai`):
   ```bash
   pip install -r requirements.txt
   ```

2. **Definir a variável de ambiente** `OPENAI_API_KEY` ou editar o código para inserir sua chave.

3. **Executar o aplicativo**:
   ```bash
   streamlit run main.py
   ```

A aplicação abrirá no navegador padrão com a interface de chat.

## Estrutura do Projeto

```
project/
│
├── main.py
├── requirements.txt   # (opcional, adicione conforme citado acima)
├── README.md
└── .gitignore
```

> Nota: como o projeto é muito simples, atualmente há apenas o `main.py`. Sinta‑se à vontade para refatorar e adicionar pastas conforme ele crescer.

## Possíveis Melhorias Futuras

- Implementar **memória de conversa** para que o modelo lembre-se de interações anteriores.
- Melhorar a **interface** com mais elementos visuais ou formatação.
- Fazer **deploy na web** (por exemplo, Streamlit Cloud, Heroku, etc.).
- Adicionar **autenticação** para limitar quem pode usar a aplicação.

## Autor

Pedro Lucca de Freitas Esteves Maciel
