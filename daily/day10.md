# Day 10 - Vector Stores and Retrievers

## What I Learned
- Vector store saves embeddings and searches by meaning, not exact keywords.
- Chroma and FAISS run locally. Pinecone and Astra DB run in cloud.
- persist_directory saves index on disk, so embedding is not repeated every run.
- k means number of chunks returned. k=2 is focused, k=6 gives more context but also noise.
- MMR gives relevant and diverse chunks, similarity can give repetitive chunks.

## My Experiment
- PDF: photosynthesis_ncert.pdf
- Total chunks stored in Chroma: 61
- Persist directory: ./chroma_db

## 5 Questions Tested
1. What is photosynthesis? - Correct, Page 20 and 2
2. Why is chlorophyll important for plants?
3. What gas is released by plants during photosynthesis?
4. What are the raw materials needed to make food in leaves?
5. Where does photosynthesis happen inside the plant cell? - Correct, Page 5, green leaf / chloroplast

## k and MMR Comparison
- k=2 returned 2 chunks
- k=6 returned 6 chunks
- Similarity and MMR gave same first result, but MMR gave more diverse next results.

## Project Update
- Completed build_index() and get_retriever() in kb.py
- build_index() adds documents only if store is empty, to avoid duplicates
