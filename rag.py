from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from llm import get_llm
from kb import build_index

retriever = build_index().as_retriever(search_kwargs={"k": 4})

rag_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Answer only from the context below. "
     "Cite the source file and page for every answer. "
     "If the context does not contain the answer, say exactly: "
     "\"I don't know from the notes.\" "
     "Do not use outside knowledge.\n\n"
     "Context:\n{context}"),
    ("human", "{question}"),
])

def format_docs(docs):
    return "\n\n".join(
        f"[{d.metadata.get('source')} - page {d.metadata.get('page')}]\n{d.page_content}"
        for d in docs
    )

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)

def ask_notes(question):
    docs = retriever.invoke(question)
    answer = rag_chain.invoke(question)
    sources = [
        f"{d.metadata.get('source')} - page {d.metadata.get('page')}"
        for d in docs
    ]
    return answer, sources