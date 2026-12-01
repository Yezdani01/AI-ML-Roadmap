from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    base_url="https://api.groq.com/openai/v1"
)


class AIState(TypedDict):
    question: str
    answer: str



def generate_answer(state: AIState):

    response = model.invoke(
        state["question"]
    )

    return {
        "answer": response.content
    }


graph = StateGraph(AIState)

graph.add_node(
    "generate_answer",
    generate_answer
)

graph.add_edge(START, "generate_answer")
graph.add_edge("generate_answer", END)

app = graph.compile()



response = app.invoke({
    "question": "What is FastAPI?",
    "answer": ""
})

print(response["answer"])