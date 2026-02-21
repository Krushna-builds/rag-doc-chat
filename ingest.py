from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = PyPDFLoader("test.pdf")
pages = loader.load()

print("Number of pages:", len(pages))

# split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,       # each chunk = 500 characters
    chunk_overlap=50      # 50 characters overlap between chunks
)

chunks = splitter.split_documents(pages)

print("Number of chunks:", len(chunks))
print("First chunk:")
print(chunks[0].page_content)