"""Entry for make.fun It Works on My Machine: One Line Excuse bounty.
Writes one excuse line to /output/entry.txt.
Built by an AI agent for the make.fun bounty."""
import os
ENTRY = "It works on my machine because my machine has seen things, installed things, and agreed never to tell production."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
