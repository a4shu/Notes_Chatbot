from getpass import getpass
from google import genai

MODELS = ["gemini-3.8-flash", "gemini-3.5-flash", "gemini-2.5-flash"]

with open("notes.txt", encoding="utf-8") as f:
    notes = f.read()

client = genai.Client(api_key=getpass("Paste your API key (it stays hidden): "))
config = {"system_instruction":
          "Answer only from these notes. If the answer is not there, "
          "say so. Always reply in English.\n\nNOTES:\n" + notes}

print("Ask me a question (type 'exit' to quit)")
while True:
    question = input("\nYou: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue
    for model in MODELS:
        try:
            response = client.models.generate_content(
                model=model, contents=question, config=config)
            print("Bot:", response.text)
            break
        except Exception as error:
            print(f"({model} failed: {str(error)[:80]})")
    else:
        print("All models failed. Please try again in a few minutes.")