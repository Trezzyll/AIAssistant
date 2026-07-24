import os
import time
from dotenv import load_dotenv
from google import genai

from wiki import search_wikipedia

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("===================================")
print("      AI Wikipedia Assistant")
print("===================================\n")

question = input("Ask a question: ")

print("\n[1/4] Receiving user question...")
print(f"Question: {question}")

# ----------------------------
# Retrieve data
# ----------------------------
print("\n[2/4] Retrieving information from Wikipedia...")

wiki_data = search_wikipedia(question)

if wiki_data is None:
    print("No information was found.")
    exit()

print("\n=== Data received from Wikipedia ===")
print(wiki_data)

# ----------------------------
# Build prompt
# ----------------------------
print("\n[3/4] Processing information with Gemini AI...")

prompt = f"""
The user asked:

{question}

The following information was retrieved from Wikipedia:

{wiki_data}

Using ONLY this information, answer the user's question.
Write 2-3 clear paragraphs.
"""

print("Prompt prepared successfully.")
print("Sending prompt to Gemini...")

start = time.time()

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt
)

elapsed = time.time() - start

print("Response received.")

# ----------------------------
# Final answer
# ----------------------------
print("\n[4/4] Final Answer\n")
print(response.text)

# ----------------------------
# Statistics
# ----------------------------
usage = response.usage_metadata

print("\n===================================")
print("Execution statistics")
print("===================================")

print(f"Prompt tokens : {usage.prompt_token_count}")
print(f"Output tokens : {usage.candidates_token_count}")
print(f"Total tokens  : {usage.total_token_count}")
print(f"Response time : {elapsed:.2f} seconds")