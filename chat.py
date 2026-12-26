from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from llm import get_llm

PERSONA = """You are StudyBuddy, a friendly tutor for a student.
Explain simply, encourage the student, and at the end of an explanation ask one small check question.
Keep answers short."""

def new_history():
    return [SystemMessage(content=PERSONA)]

def chat(history, user_text, keep_last=4):
    history = history + [HumanMessage(content=user_text)]

    if keep_last is None:
        messages_to_send = history
    else:
        # Keep system message always + only last 4 messages
        messages_to_send = [history[0]] + history[1:][-keep_last:]

    llm = get_llm()
    reply = llm.invoke(messages_to_send)

    new_history_list = messages_to_send + [AIMessage(content=reply.content)]
    return reply.content, new_history_list