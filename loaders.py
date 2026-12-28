import glob
from langchain_community.document_loaders import TextLoader, PyPDFLoader, WebBaseLoader

def load_txt(path="data/sample.txt"):
    return TextLoader(path, encoding="utf-8").load()

def load_pdfs(folder="data"):
    docs = []
    for file in glob.glob(f"{folder}/*.pdf"):
        docs.extend(PyPDFLoader(file).load())
    return docs

def load_web(url="https://en.wikipedia.org/wiki/Photosynthesis"):
    return WebBaseLoader(url).load()

def load_all_notes():
    # Only PDF notes for app summary button
    return load_pdfs()