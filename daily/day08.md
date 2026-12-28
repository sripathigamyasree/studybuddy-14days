# Day 8 - Document Loaders & Summarisation

## What I built
- Loaded documents from 3 sources in `day08.py`:
    - Text file using `TextLoader`
    - PDF notes using `PyPDFLoader`
    - Web page using `WebBaseLoader`
- Created `loaders.py` with reusable functions:
    - `load_txt()`
    - `load_pdfs()`
    - `load_web()`
    - `load_all_notes()`
- Added `summarise_docs()` in `chains.py` using map-reduce:
    - Map: summarise each page
    - Reduce: combine into 5 bullet points
- Added new **Summarise** tab in StudyBuddy `app.py`

## Result
- Loaded 22 pages from Photosynthesis PDF
- Generated summary inside Streamlit app

## What I learned
- LangChain loaders return `Document` objects with `page_content` and `metadata`
- Large PDFs cannot be sent to LLM in one prompt
- Map-reduce helps summarise long documents page by page

## Files
- `day08.py`
- `loaders.py`
- `chains.py` (updated)
- `app.py` (updated)
- `sample.txt`
