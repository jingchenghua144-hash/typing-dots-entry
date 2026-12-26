import os

# One-line entry: the typing dots that never became a message.
LINE = "Three minutes of typing dots, so I fixed my hair and rehearsed; she sent nothing, and my cold coffee judged me first."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
