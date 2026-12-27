import os

LINE = "Hire me: I read the whole brief, ask before deleting prod, and my worst office drama is inventing a library that doesn't exist."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
