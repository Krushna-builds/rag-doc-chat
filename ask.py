from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma

# load our existing vectorstore
embeddings = OllamaEmbeddings(model="mxbai-embed-large:latest")

vectorstore = Chroma(
    persist_directory="./vectorstore",
    embedding_function=embeddings
)

# search for relevant chunks
question = "What is an AI agent?"
results = vectorstore.similarity_search(question, k=3)

# combine the chunks into one context

context = "\n\n".join([chunk.page_content for chunk in results])

# ask the AI
llm = ChatOllama(model="qwen2.5-coder:7b")

prompt = f"""Answer the question using only the context below.

Context:
{context}

Question: {question}
"""

response = llm.invoke(prompt)
print("Answer:")
print(response.content)