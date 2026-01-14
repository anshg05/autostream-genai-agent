from langgraph.graph import StateGraph, END
from app.agent import AutoStreamAgent
from app.state import ConversationState

agent = AutoStreamAgent()

def process_message(state: dict) -> dict:
    """
    LangGraph node:
    - Reads user_input from dict state
    - Converts dict -> ConversationState
    - Calls agent logic
    - Writes response back to dict
    """

    # Restore domain state
    conv_state = ConversationState()
    conv_state.__dict__.update(state)

    # Run agent logic
    response = agent.handle_message(conv_state.user_input)

    # Persist updates
    conv_state.response = response

    return conv_state.__dict__


def build_graph():
    graph = StateGraph(dict)

    graph.add_node("process", process_message)
    graph.set_entry_point("process")
    graph.add_edge("process", END)

    return graph.compile()
