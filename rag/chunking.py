from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap = 200,
        separators = [
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )
    chunks = text_splitter.split_documents(documents)
    return chunks

if  __name__ == "__main__":
    from ingest import load_all_docs
    docs = load_all_docs()
    chunks = split_documents(docs)
    print(f"\n Total chunks created: {len(chunks)}")
    print("\n Sample Chunk: \n")
    print(chunks[0].page_content)