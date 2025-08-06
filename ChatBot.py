from langgraph.graph import StateGraph
from typing import TypedDict, List

class ChatState(TypedDict):
    history: List[str]
    user_input: str
    exit: bool

def greet(state):
    print("Bot: Hello! How can I help you?")
    state['exit'] = False
    return state

def ask_question(state):
    print(f"[DEBUG] enter ask_question, exit={state.get('exit')}")
    state['user_input'] = input("You: ")
    return state

def process_answer(state):
    print(f"[DEBUG] enter process_answer, exit={state.get('exit')}")
    if state['user_input'].strip().lower() == "exit":
        print("Bot: Goodbye!")
        state['exit'] = True
        return state
    else:
        state['history'].append(f"You: {state['user_input']}")
        print(f"Bot: You said '{state['user_input']}'")
        return state

def decision(state):
    if state.get('exit'):
        return None
    return "ask_question"

chat_graph = StateGraph(ChatState)
chat_graph.add_node("greet", greet)
chat_graph.add_node("ask_question", ask_question)
chat_graph.add_node("process_answer", process_answer)
chat_graph.add_edge("greet", "ask_question")
chat_graph.add_edge("ask_question", "process_answer")  # This was missing!
chat_graph.add_conditional_edges("process_answer", decision)
chat_graph.set_entry_point("greet")

if __name__ == "__main__":
    initial_state = ChatState(history=[], user_input="", exit=False)
    compiled_graph = chat_graph.compile()
    compiled_graph.invoke(initial_state)
