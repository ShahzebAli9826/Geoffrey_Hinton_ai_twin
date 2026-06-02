from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vecotr_store = Chroma(
    persist_directory= "chroma_db",
    embedding_function=embedding_model
)

def retrieve_documents(query, k = 4):
    results = vecotr_store.similarity_search(
        query,
        k=k
    )
    return results

if __name__ == "__main__":

    query = "How does backpropagation work?"

    results = retrieve_documents(query)

    print("\nTop Retrieved Chunks:\n")

    for i, doc in enumerate(results):

        print(f"\n--- Result {i+1} ---\n")

        print(doc.page_content[:1000])
