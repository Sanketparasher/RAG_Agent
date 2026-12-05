
from datetime import date
from dotenv import load_dotenv
from google import genai
from google.genai import types
import csv

load_dotenv()
client = genai.Client()
def add_expense(date: str, category: str, amount: float) -> str:
    """Save an expense with date (YYYY-MM-DD), category, and amount to expenses.csv."""
    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category.lower(), amount])
    return f"Saved: {amount} for {category} on {date}."

def read_expenses() -> str:
    """Read all saved expenses from expenses.csv."""
    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)
        rows = []
        for row in reader:
            rows.append(f"{row[0]} | {row[1]} | {row[2]}")
    return "\n".join(rows)

def delete_expense(category: str) -> str:
    """Delete all expenses matching a given category from expenses.csv."""
    kept = []
    deleted =0
    with open("expenses.csv", "r") as file:
        for row in csv.reader(file):
            if row[1] != category.lower():
                kept.append(row)
            else:
                deleted += 1
        if deleted == 0:
         return f"No expenses found for category '{category}'." 
    with open("expenses.csv", "w", newline="") as file:
        csv.writer(file).writerows(kept)
    return f"Deleted all '{category}' expenses."

config = types.GenerateContentConfig(
    tools=[add_expense, read_expenses, delete_expense],
    system_instruction=f"Today's date is {date.today()}.",
)
# response = client.models.generate_content(
#     model="gemini-3.5-flash-lite",
#     contents="I spent 200 on coffee today", 
#     config=config
# )
# print(response.text)
chat = client.chats.create(model="gemini-3.5-flash-lite", config=config)
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = chat.send_message(user_input)
    print("Agent:", response.text)