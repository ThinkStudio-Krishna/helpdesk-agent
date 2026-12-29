"""LangGraph workflow: retrieve -> answer, or escalate when nothing matches."""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from tools import DOCS, search

class State(TypedDict, total=False):
    question: str
    doc_id: str | None
    answer: str

def retrieve(state: State) -> State:
    for attempt in range(3):
        try:
            return {"doc_id": search(state["question"])}
        except ConnectionError:
            if attempt == 2:
                return {"doc_id": None}
    return {"doc_id": None}

def answer(state: State) -> State:
    return {"answer": DOCS[state["doc_id"]]}

def escalate(state: State) -> State:
    return {"answer": "No matching document. Escalated to a human."}

g = StateGraph(State)
g.add_node("retrieve", retrieve)
g.add_node("answer", answer)
g.add_node("escalate", escalate)
g.add_edge(START, "retrieve")
g.add_conditional_edges("retrieve", lambda s: "answer" if s["doc_id"] else "escalate", ["answer", "escalate"])
g.add_edge("answer", END)
g.add_edge("escalate", END)
app = g.compile()
