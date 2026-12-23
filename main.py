import os

ENTRY = "Still empty. I have started telling people you are in a meeting with the kettle."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



