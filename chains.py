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

from schemas import FlashcardSet, QuizSet

def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)
    return card_maker.invoke(f"Make exactly 5 flashcards about {topic} for a college student.")

def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)
    result = quiz_maker.invoke(f"Make exactly 3 MCQ questions about {topic}. Each question must have exactly 4 options and correct_index between 0 and 3.")
    for q in result.questions:
        assert len(q.options) == 4
        assert 0 <= q.correct_index <= 3
    return result
def summarise_docs(docs):
    # Map: summarise each page, first 6 pages to save API calls
    page_summaries = []
    for doc in docs[:6]:
        prompt = f"Summarise this page in 2 lines:\n\n{doc.page_content[:3000]}"
        page_summaries.append(llm.invoke(prompt).content)

    # Reduce: combine all page summaries
    reduce_prompt = (
        "Combine these page summaries into one final summary "
        "in 5 bullet points for a student:\n\n"
        + "\n".join(page_summaries)
    )
    return llm.invoke(reduce_prompt).content