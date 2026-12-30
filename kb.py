from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

PERSIST_DIR = "./chroma_db"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def get_vectorstore():
    return Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embeddings,
        collection_name="studybuddy",
    )

def build_index():
    vectorstore = get_vectorstore()

    if vectorstore._collection.count() > 0:
        print("Index already exists. Total chunks:", vectorstore._collection.count())
        return vectorstore

    loader = PyPDFLoader("data/photosynthesis_ncert.pdf")
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(docs)

    vectorstore.add_documents(chunks)
    print("Index created. Total chunks:", len(chunks))
    return vectorstore

def get_retriever(k=4, search_type="similarity"):
    vectorstore = build_index()
    return vectorstore.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )