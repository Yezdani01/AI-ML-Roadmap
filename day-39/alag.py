from langgraph.checkpoint.sqlite import SqliteSaver
memory = InMemorySaver()


with SqliteSaver.from_conn_string(
    "checkpoints.sqlite"
) as memory:

    app = graph.compile(
        checkpointer=memory
    )

    while True:

        question = input("\nYou: ")

        if question.lower().strip() in ["exit", "quit"]:
            break

        if not question.strip():
            continue

        response = app.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ]
            },
            config=config
        )

        print("AI:", response["messages"][-1].content)