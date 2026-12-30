from kb import build_index, get_retriever

build_index()

questions = [
    "What is photosynthesis?",
    "Why is chlorophyll important for plants?",
    "What gas is released by plants during photosynthesis?",
    "What are the raw materials needed to make food in leaves?",
    "Where does photosynthesis happen inside the plant cell?",
]

retriever = get_retriever(k=2)

for q in questions:
    print("\n" + "=" * 60)
    print("Q:", q)
    docs = retriever.invoke(q)
    for i, doc in enumerate(docs, 1):
        print(f"\n--- Result {i} ---")
        print(doc.page_content[:500])
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))

print("\n\n##### k=2 vs k=6 #####")
q = questions[3]
for k in [2, 6]:
    docs = get_retriever(k=k).invoke(q)
    print(f"\nk={k} returned {len(docs)} chunks")

print("\n\n##### Similarity vs MMR #####")
for search_type in ["similarity", "mmr"]:
    docs = get_retriever(k=3, search_type=search_type).invoke(q)
    print(f"\n{search_type.upper()}:")
    for doc in docs:
        print("-", doc.page_content[:120].replace("\n", " "))