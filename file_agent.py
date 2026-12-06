from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client= genai.Client()

LOG_FOLDER = Path("sample_logs")

def list_files() -> str:
    """List all files inside the sample_logs folder."""
    names = []
    for item in LOG_FOLDER.iterdir():
        if item.is_file():
            names.append(item.name)
    return "\n".join(names)

def read_file(filename: str) -> str:
    """Read the text inside a file in sample_logs."""
    target = LOG_FOLDER / Path(filename).name
    if not target.is_file():
        return f"File '{filename}' not found in sample_logs."
    return target.read_text(encoding="utf-8")

def rename_file(old_name: str, new_name: str) -> str:
    """Rename a file inside sample_logs after asking the user for approval."""
    old_path = LOG_FOLDER / Path(old_name).name
    new_path = LOG_FOLDER / Path(new_name).name
    if not old_path.is_file():
        return f"File '{old_name}' not found."
    answer = input(f"\n[APPROVAL] Rename '{old_path.name}' to '{new_path.name}'? [y/N]: ")
    if answer.lower() != "y":
        return "Action cancelled by user."
    old_path.rename(new_path)
    return f"Renamed '{old_path.name}' to '{new_path.name}'."

config = types.GenerateContentConfig(
    tools=[list_files, read_file, rename_file],
    system_instruction="You are a helpful file and log analyzer for the sample_logs folder.",
)
chat = client.chats.create(model="gemini-3.5-flash-lite", config=config)
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    print("Agent:", chat.send_message(user_input).text)