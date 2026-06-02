from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredPowerPointLoader
)
from pathlib import Path

DATA_PATH = Path("data")

PAPERS_PATH = DATA_PATH / "papers"
INTERVIEWS_PATH = DATA_PATH / "interviews"
LECTURES_PPT_PATH = DATA_PATH / "lectures_ppt"
LECTURES_PATH = DATA_PATH / "lectures"

def load_papers():
    documents = []
    pdf_files = PAPERS_PATH.glob("*.pdf")
    for file in pdf_files:
        loader = PyPDFLoader(str(file))
        docs = loader.load()

        documents.extend(docs)

        print(f"Loaded PDF: {file.name}")
    return documents

def load_interviews():
    documents = []
    txt_files = INTERVIEWS_PATH.glob("*.txt")
    for file in txt_files:
        loader = TextLoader(str(file), encoding="utf-8")
        docs = loader.load()
        documents.extend(docs)

        print(f"Loaded Txt: {file.name}")
    return documents

def load_ppt_files():
    documents = []

    ppt_files = LECTURES_PPT_PATH.glob("*.pptx")

    for file in ppt_files:
        loader = UnstructuredPowerPointLoader(str(file))
        docs = loader.load()

        documents.extend(docs)

        print(f"Loaded PPT: {file.name}")

    return documents

def load_lectures():
    documents = []

    txt_files = LECTURES_PATH.glob("*.txt")

    for file in txt_files:
        loader = TextLoader(str(file), encoding="utf-8")
        docs = loader.load()

        documents.extend(docs)

        print(f"Loaded Lecture TXT: {file.name}")

    return documents

def load_all_docs():
    papers = load_papers() 
    interviews = load_interviews() 
    lectures = load_lectures() 
    ppt_docs = load_ppt_files() 
    all_documents = ( papers + interviews + lectures + ppt_docs ) 
    print(f"\nTotal documents loaded: {len(all_documents)}") 
    return all_documents
