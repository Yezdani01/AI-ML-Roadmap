from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

class RefundState(TypedDict):
    amount: int
    approved: bool
    result: str


def request_approval(state: RefundState):

    decision = interrupt({
        "message": "Do you approve this refund?",
        "amount": state["amount"]
    })

    return {
        "approved": decision
    }

def process_refund(state: RefundState):

    if state["approved"]:
        return {
            "result": "Refund approved and processed."
        }

    return {
        "result": "Refund rejected."
    }



graph = StateGraph(RefundState)

graph.add_node(
    "request_approval",
    request_approval
)

graph.add_node(
    "process_refund",
    process_refund
)

graph.add_edge(START, "request_approval")

graph.add_edge(
    "request_approval",
    "process_refund"
)

graph.add_edge("process_refund", END)

memory = InMemorySaver()

app = graph.compile(
    checkpointer=memory
)


config = {
    "configurable": {
        "thread_id": "refund_1"
    }
}

response = app.invoke(
    {
        "amount": 500,
        "approved": False,
        "result": ""
    },
    config=config
)

print(response)


response = app.invoke(
    Command(resume=True),
    config=config
)

print(response["result"])