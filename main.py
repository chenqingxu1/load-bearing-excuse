import os

ENTRY = "It was a two-week workaround in 2021; now three teams, the billing job, and my job security all lean on it, so we call it architecture."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
