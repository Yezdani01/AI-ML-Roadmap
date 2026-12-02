from langgraph.graph import StateGraph, MessagesState
from langgraph.graph import START, END

from langgraph.prebuilt import ToolNode, tools_condition

from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.sqlite import SqliteSaver

from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    base_url="https://api.groq.com/openai/v1"
)


# Binding tools makes their definitions available to the LLM. It does not execute them.

@tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


@tool
def divide(a: float, b: float) -> float:
    """Divide the first number by the second."""
    return a / b


tools = [add, multiply, divide]

model_with_tools = model.bind_tools(tools)


# Create the agent node
def agent(state: MessagesState):

    response = model_with_tools.invoke(
        state["messages"] #Contains the conversation history, including any tool results from previous steps.
    )

    return {
        "messages": [response] #Returns a new message, which the message reducer merges into the existing state.The response could be a direct answer or a request to execute a tool.
    }


tool_node = ToolNode(tools)

# LangGraph provides a prebuilt node called ToolNode,It handles operations such as reading tool calls from the AI message, identifying the requested tools, passing the arguments, executing the tools and creating corresponding ToolMessage objects.

# For tool-calling agents, LangGraph provides a predefined routing function:
# from langgraph.prebuilt import tools_condition

def route_agent(state):

    last_message = state["messages"][-1]

    if last_message.tool_calls:
        return "tools"

    return END


graph = StateGraph(MessagesState)
memory = InMemorySaver() #for the time being

graph.add_node("agent", agent)

graph.add_node("tools", ToolNode(tools))

graph.add_edge(START, "agent")

graph.add_conditional_edges(
    "agent",
    tools_condition
)


graph.add_edge("tools", "agent")



# Implementing conversation memory
# Define a configuration:
config = {
    "configurable": {
        "thread_id": "chat_1"
    }
}



# app = graph.compile()
app = graph.compile(
    checkpointer=memory
)



# response = app.invoke({
#     "messages": [
#         HumanMessage(
#             content="Multiply 10 and 20"
#         )
#     ]
# })


with SqliteSaver.from_conn_string(
    "checkpoints.sqlite"
) as checkpointer:

    app = graph.compile(
        checkpointer=checkpointer
    )

    response = app.invoke(
        {
            "messages": [
                HumanMessage(content="Hello")
            ]
        },
        config=config
    )

    print(response["messages"][-1].content)

# print(response["messages"][-1].content)





