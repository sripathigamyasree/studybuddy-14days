from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from llm import get_llm 
llm = get_llm()
parser = StrOutputParser()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are StudyBuddy, a friendly tutor. Explain topics clearly with one real-life example."),
    ("human", "Explain {topic} for a {level} level student in simple words.")
])

explain_chain = explain_prompt | llm | parser


points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision points:\n\n{explanation}"
)

study_chain = {"explanation": explain_chain} | points_prompt | llm | parser

if __name__ == "__main__":
    print("=== Single Topic Test ===")
    print(explain_chain.invoke({"topic": "Photosynthesis", "level": "school"}))

    print("\n=== Batch Test: 3 Topics ===")
    topics = [
        {"topic": "Photosynthesis", "level": "college"},
        {"topic": "Inflation", "level": "college"},
        {"topic": "Neural Networks", "level": "college"},
    ]

    results = study_chain.batch(topics)

    for topic, result in zip(topics, results):
        print(f"\n--- {topic['topic']} ---")
        print(result)