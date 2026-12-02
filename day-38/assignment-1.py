from typing import TypedDict
from langgraph.graph import START,END,StateGraph


class State(TypedDict):
    number: int


#creating the nodes

def add(state: State):
    return{
        "number": state["number"] + 5
    }

def multiply(state: State):
    return{
        "number": state["number"] * 3
    }

graph = StateGraph(State)

graph.add_node("add",add)
graph.add_node("multiply",multiply)



graph.add_edge(START,"add")
graph.add_edge("add","multiply")
graph.add_edge("multiply",END)



app = graph.compile()



response = app.invoke({
    "number":10
})

print(response)