from typing import TypedDict
from langgraph.graph import state,START,END,StateGraph

class State(TypedDict):
    number: int
    result: int


def even_number(state:State):
    return{
        "number": state["number"],
        "result": state["result"] * 2
    }

def odd_number(state:State):
    return{
        "number": state["number"],
        "result": state["result"] // 2
    }

def route_number(state:State):
    if state["number"] % 2 == 0:
        return "even"
    else:
        return "odd"


graph = StateGraph(State)


graph.add_node("even_number",even_number)
graph.add_node("odd_number",odd_number)

graph.add_conditional_edges(START,route_number,{
    "even":"even_number",
    "odd":"odd_number"
})

graph.add_edge("even_number",END)
graph.add_edge("odd_number",END)

app = graph.compile()

response1 = app.invoke({
    "number":10,
    "result":10
})

response2 = app.invoke({
    "number":7,
    "result":7
})

print(response1,response2)