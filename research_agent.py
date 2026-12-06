from ddgs import DDGS
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition



def web_search(query: str) -> str:
    """Search the web and return top 3 results."""
    try:
        results = DDGS().text(query, max_results=3)
    except Exception as e:
        return f"Search failed ({e}). Try simpler keywords."

    lines = []
    for r in results:
        lines.append(f"- {r['title']}: {r['body']} ({r['href']})")
    return "\n".join(lines)

def save_report(filename: str, content: str) -> str:
    """Save a Markdown report to a .md file in the current folder."""
    safe_name = Path(filename).name
    Path(safe_name).write_text(content, encoding="utf-8")
    return f"Report saved to {safe_name}."

load_dotenv()
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
llm_with_tools = llm.bind_tools([web_search, save_report])

def agent_node(state: MessagesState):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}

graph = StateGraph(MessagesState)
graph.add_node("agent", agent_node)
graph.add_node("tools", ToolNode([web_search, save_report]))
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")
app = graph.compile()
topic = input("Enter a research topic: ")
prompt = f"Research '{topic}' using 2 web searches, then save a clean Markdown report to 'report.md'."
result = app.invoke({"messages": [("user", prompt)]})
print(result["messages"][-1].content)