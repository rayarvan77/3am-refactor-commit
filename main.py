import os

LINE = "Renamed every helper to match the vibe at 3 a.m., merged the utils nobody owned, and since the build still passes I am calling it done."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
