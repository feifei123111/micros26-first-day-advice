import os

LINE = "Ship something small today, break nothing, and write down every assumption \u2014 day one is for learning the map, not moving the furniture."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
