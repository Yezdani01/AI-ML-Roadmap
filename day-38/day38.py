#langgraph

# Let's build a graph that receives a number, adds 10 and then multiplies the result by 2.

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# define a state
class State(TypedDict):
    number: int

# Our graph will maintain a dictionary containing an integer called number.

# create the nodes

def add_ten(state: State):
    return {
        "number": state["number"] + 10
    }

def multiply_two(state: State):
    return{
        "number": state["number"] * 2
    }


# Initialize StateGraph

graph = StateGraph(State)


graph.add_node("add_ten",add_ten)

graph.add_node("multiply_two", multiply_two)



# Connect the nodes using edges

graph.add_edge(START, "add_ten")

graph.add_edge("add_ten", "multiply_two")

graph.add_edge("multiply_two", END)



# Compile the graph

app = graph.compile()


response = app.invoke({
    "number": 5
})

print(response)

# LangGraph can generate a Mermaid representation of your workflow.
print(app.get_graph().draw_mermaid())


with open("graph.png", "wb") as f:
    f.write(
        app.get_graph().draw_mermaid_png()
    )