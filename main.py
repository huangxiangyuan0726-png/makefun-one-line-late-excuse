import os

LINE = "Sorry I'm late — my neighbor's toddler hid my shoes, then charged me one cookie per shoe to reveal the crime scene."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
