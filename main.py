"""It works on my machine: one-line excuse (make.fun bounty)."""
import os

ENTRY = "It works on my machine because my machine has seen things, installed things, and sworn never to tell production."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
