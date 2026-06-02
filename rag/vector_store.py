from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from ingest import load_all_docs
from chunking import split_documents

embedding_model = HuggingFaceBgeEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)

docs = load_all_docs()

chunks = split_documents(docs)

print(f"Total chunks: {len(chunks)}")

vector_store = Chroma.from_documents(
    documents = chunks,
    embedding = embedding_model,
    persist_directory="chroma_db"
)

vector_store.persist()

print("ChromaDB created successfully!")