from langgraph.graph import StateGraph
from typing import TypedDict
import datetime

class ChatState(TypedDict):
    user_input: str
    intent: str
    exit: bool

def ask_question(state):
    state['user_input'] = input("You: ")
    if state['user_input'].strip().lower() == "exit":
        state['exit'] = True
    return state

def handle_intent(state):
    if state.get('exit'):
        print("Bot: Goodbye!")
        return state
    user_text = state['user_input'].lower()
    if 'time' in user_text:
        state['intent'] = "get_time"
    elif 'weather' in user_text:
        state['intent'] = "get_weather"
    else:
        state['intent'] = "chat"
    return state

def get_time(state):
    now = datetime.datetime.now().strftime("%H:%M")
    print(f"Bot: The current time is {now}")
    return state

def get_weather(state):
    print("Bot: Sorry, live weather lookup not implemented in this demo.")
    return state

def fallback_chat(state):
    print(f"Bot: Sorry, I can only tell time or (pretend to) check weather.")
    return state

def decision(state):
    if state.get('exit'):
        return None
    intent = state.get('intent')
    if intent == "get_time":
        return "get_time"
    elif intent == "get_weather":
        return "get_weather"
    return "fallback_chat"

tool_graph = StateGraph(ChatState)
tool_graph.add_node("ask", ask_question)
tool_graph.add_node("intent", handle_intent)
tool_graph.add_node("get_time", get_time)
tool_graph.add_node("get_weather", get_weather)
tool_graph.add_node("fallback", fallback_chat)

tool_graph.add_edge("ask", "intent")
tool_graph.add_conditional_edges("intent", decision)

# Loop back after actions
tool_graph.add_edge("get_time", "ask")
tool_graph.add_edge("get_weather", "ask")
tool_graph.add_edge("fallback", "ask")

tool_graph.set_entry_point("ask")

if __name__ == "__main__":
    compiled_graph = tool_graph.compile()
    initial_state = ChatState(user_input="", intent="", exit=False)
    compiled_graph.invoke(initial_state)
