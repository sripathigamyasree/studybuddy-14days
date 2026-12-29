# Day 9 - Split Text and Embeddings

## Chunking Experiment
- Chunk size 300: ___ chunks. Very small, context breaks more.
- Chunk size 1000: ___ chunks. Balanced size.
- Chunk size 2000: ___ chunks. Very big, search will be less precise.

## My Choice
I chose chunk_size=1000 and chunk_overlap=200.
Reason: 1000 is not too small and not too big. It keeps enough context for answering questions, and 200 overlap prevents losing meaning at chunk borders.

## Embeddings
Used HuggingFaceEmbeddings with all-MiniLM-L6-v2 model.
Embedding size: 384 numbers.

## Cosine Similarity Learning
Related photosynthesis sentences got higher similarity scores.
Unrelated sentences like biryani, cricket and phone got low scores.
This proves embeddings capture meaning, not just words.
