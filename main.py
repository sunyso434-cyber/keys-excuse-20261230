import os

line = (
    "We didn't lock you out, we clocked out: three mornings on the hook "
    "by the door and we figured we'd been promoted to decoration while "
    "the spare under the mat covered our shift."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
