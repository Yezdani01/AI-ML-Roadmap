#conditional routing
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class StudentState(TypedDict):
    marks: int
    result: str

def check_marks(state: StudentState):
    print("Checking marks...")
    return {}



def pass_node(state: StudentState):
    return {"result": "Passed"}


def fail_node(state: StudentState):
    return {"result": "Failed"}



def route_student(state: StudentState):

    if state["marks"] >= 40:
        return "pass"
    else:
        return "fail"


graph = StateGraph(StudentState)

graph.add_node("check_marks", check_marks)
graph.add_node("pass_node", pass_node)
graph.add_node("fail_node", fail_node)


graph.add_edge(START, "check_marks")

graph.add_conditional_edges("check_marks",route_student,
    {
        "pass": "pass_node",
        "fail": "fail_node"
    }
)

graph.add_edge("pass_node", END)
graph.add_edge("fail_node", END)

app = graph.compile()

response = app.invoke({
    "marks": 75,
    "result": ""
})

print(response)