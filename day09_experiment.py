import numpy as np
from itertools import combinations
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

loader = PyPDFLoader("data/photosynthesis_ncert.pdf")
docs = loader.load()
print("Total pages:", len(docs))

for size in [300, 1000, 2000]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=int(size * 0.2)
    )
    chunks = splitter.split_documents(docs)
    print(f"\nChunk size {size}: {len(chunks)} chunks")
    print(chunks[0].page_content[:300])

sentences = [
    "Photosynthesis is the process by which plants make food using sunlight.",
    "Chlorophyll in leaves captures light energy for photosynthesis.",
    "Plants release oxygen during photosynthesis.",
    "I like eating biryani on Sunday.",
    "The cricket match starts at 7 pm today.",
    "My phone battery is low, I need a charger.",
]

emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectors = emb.embed_documents(sentences)
print("\nEmbedding size:", len(vectors[0]))

def cosine(x, y):
    x, y = np.array(x), np.array(y)
    return np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y))

print("\nCosine Similarity Table:")
for i, j in combinations(range(len(sentences)), 2):
    score = cosine(vectors[i], vectors[j])
    print(f"S{i+1} vs S{j+1}: {score:.3f}")