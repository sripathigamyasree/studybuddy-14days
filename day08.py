import os
from langchain_community.document_loaders import TextLoader, PyPDFLoader, WebBaseLoader

# 1. Text file
txt_docs = TextLoader("data/sample.txt", encoding="utf-8").load()
print("TXT docs:", len(txt_docs))
print("TXT metadata:", txt_docs[0].metadata)
print(txt_docs[0].page_content[:200])
print("-" * 40)

# 2. PDF files in data folder
import glob
pdf_files = glob.glob("data/*.pdf")
print("PDF files found:", pdf_files)

pdf_docs = []
for file in pdf_files:
    docs = PyPDFLoader(file).load()
    print(file, "pages:", len(docs))
    pdf_docs.extend(docs)

if pdf_docs:
    print("Total PDF pages:", len(pdf_docs))
    print("PDF metadata:", pdf_docs[0].metadata)
    print(pdf_docs[0].page_content[:200])
else:
    print("No PDF found in data folder")
print("-" * 40)
# 3. Web page
web_docs = WebBaseLoader("https://en.wikipedia.org/wiki/Photosynthesis").load()
print("WEB docs:", len(web_docs))
print("WEB metadata:", web_docs[0].metadata)
print(web_docs[0].page_content[:200])
# 4. Summarise
from llm import get_llm

llm = get_llm()

# Stuff method: web page, first 6000 characters only
web_text = web_docs[0].page_content[:6000]
stuff_prompt = f"Summarise this photosynthesis web page in 5 bullet points for a student:\n\n{web_text}"
stuff_summary = llm.invoke(stuff_prompt).content
print("\n--- STUFF SUMMARY (WEB) ---")
print(stuff_summary)

# Map-Reduce method: PDF, first 6 pages to save API calls
page_summaries = []
for i, doc in enumerate(pdf_docs[:6]):
    prompt = f"Summarise this page in 2 lines:\n\n{doc.page_content[:3000]}"
    summary = llm.invoke(prompt).content
    page_summaries.append(summary)
    print(f"Page {i+1} summarised")

reduce_prompt = "Combine these page summaries into one final summary in 5 bullet points:\n\n" + "\n".join(page_summaries)
final_summary = llm.invoke(reduce_prompt).content
print("\n--- MAP-REDUCE SUMMARY (PDF) ---")
print(final_summary)