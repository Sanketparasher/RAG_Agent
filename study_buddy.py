import chromadb
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection("notes")

chunks = Path("study_notes.txt").read_text(encoding="utf-8").split("\n\n")
for i, chunk in enumerate(chunks):
    collection.add(documents=[chunk], ids=[f"chunk_{i}"])

def search_notes(query: str) -> str:
    """Search study_notes for paragraphs related to the question."""
    results = collection.query(query_texts=[query], n_results=2)
    return "\n\n".join(results["documents"][0])

config = types.GenerateContentConfig(
    tools=[search_notes],
    system_instruction="You are a Study Buddy. Always use search_notes before answering. Answer ONLY from the notes—if it's not in the notes, say so. You can also quiz the user!",
)
chat = client.chats.create(model="gemini-3.5-flash-lite", config=config)
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    print("Agent:", chat.send_message(user_input).text)