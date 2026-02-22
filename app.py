import streamlit as st
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma

st.title("📄 Chat with your PDF")

# load vectorstore
embeddings = OllamaEmbeddings(model="mxbai-embed-large:latest")
vectorstore = Chroma(
    persist_directory="./vectorstore",
    embedding_function=embeddings
)

# text input box
question = st.text_input("Ask something about your document:")

if question:
    with st.spinner("Thinking..."):
        # search chunks
        results = vectorstore.similarity_search(question, k=3)
        context = "\n\n".join([chunk.page_content for chunk in results])

        # ask AI
        llm = ChatOllama(model="qwen2.5-coder:7b")
        prompt = f"""Answer the question using only the context below.

Context:
{context}

Question: {question}
"""
        response = llm.invoke(prompt)

    st.write("### Answer:")
    st.write(response.content)