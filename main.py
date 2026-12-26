import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write('She typed for three full minutes, so I rehearsed my reply, fixed my hair, and got dumped by three dots and a read receipt.' + "\n")
