from rag import ask_notes

questions = [
    "What is photosynthesis?",
    "Where does photosynthesis take place?",
    "What is the role of chlorophyll?",
    "What are the raw materials for photosynthesis?",
    "What is released during photosynthesis?",
    "Who won IPL 2026?",
    "What is the capital of France?",
]

for q in questions:
    ans, src = ask_notes(q)
    print("\nQ:", q)
    print("A:", ans)
    print("Sources:", src)