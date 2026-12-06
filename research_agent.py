from ddgs import DDGS
from pathlib import Path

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

print(save_report("test_report.md", "# Test Report\nIt works!"))