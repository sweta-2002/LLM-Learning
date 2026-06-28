import os
from langgraph.graph import StateGraph,START, END
from typing import TypedDict, List, Union
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    messages: List[Union[HumanMessage, AIMessage]]

llm = ChatGroq(model="llama-3.1-8b-instant",api_key = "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")

def process(state:AgentState) -> AgentState:
    """this node is used to solve the user input"""
    response = llm.invoke(state['messages'])
    state["messages"].append(AIMessage(content=response.content))
    print(f"\n AI: {response.content}")
    print("CURRENT STATE: ",state["messages"])
    return state

graph = StateGraph(AgentState)
graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)
agent = graph.compile()

conversation_history = []
user_input = input("Enter;")
while user_input != "exit":
    conversation_history.append(HumanMessage(content=user_input))
    result = agent.invoke({"messages": conversation_history})
    conversation_history = result["messages"]
    user_input = input("Enter: ")


with open("logging.txt", "w") as file:
    file.write("Your conversaitob Log:\n")

    for message in conversation_history:
        if isinstance(message, HumanMessage):
            file.write(f"You : {message.content}\n")
        elif isinstance(message, AIMessage):
            file.write(f"AI : {message.content}\n\n")
    file.write("End of Conversation")
print("Conversation saved to logging.txt")