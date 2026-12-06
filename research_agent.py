from ddgs import DDGS
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI



def web_search(query: str) -> str:
    """Search the web and return top 3 results."""
    results = DDGS().text(query, max_results=3)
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

print(llm_with_tools.invoke("Search the web for solid state batteries").tool_calls)