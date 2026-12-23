import os

ENTRY = "Still empty. I have started telling people you are busy with the kettle."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



