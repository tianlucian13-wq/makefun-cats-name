"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = 'Mochi — because on his first night home he climbed onto the warm rice cooker, sat there like a steamed rice cake, and refused to move for three hours.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
