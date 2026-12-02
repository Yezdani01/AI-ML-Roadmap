from langgraph.graph import StateGraph,state,START,END
from typing import TypedDict
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    base_url="https://api.groq.com/openai/v1"
)

class State(TypedDict):
    question: str
    answer: str


graph = StateGraph(State)

def generate_answer(state:State):
    response = model.invoke(
        state["question"]
    )

    return{
        "answer":response.content
    }


graph.add_node("generate_answer",generate_answer)


graph.add_edge(START,"generate_answer")
graph.add_edge("generate_answer",END)


app = graph.compile()

response = app.invoke({
    "question":"what is langgraph",
    "answer":""
})

print(response["answer"])
