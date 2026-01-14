from app.langgraph_agent import build_graph

if __name__ == "__main__":
    graph = build_graph()

    # LangGraph state must be a dict
    state = {
        "intent": None,
        "in_lead_flow": False,
        "name": None,
        "email": None,
        "platform": None,
        "history": [],
        "user_input": None,
        "response": None,
    }

    print("AutoStream AI Agent (LangGraph-enabled). Type 'exit' to quit.\n")

    while True:
        user_input = input("User: ")
        if user_input.lower() == "exit":
            break

        state["user_input"] = user_input

        state = graph.invoke(state)

        print("Agent:", state["response"])
