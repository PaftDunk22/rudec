import subprocess

inputs = [
    "10x10:4151051111/1422322211:41234",
    "5",
    "2,4",
    "3",
    "3,9",
    "L",
    "1",
    "4,1",
    "1",
    "9,7",
    "0"
]

input_str = "\n".join(inputs) + "\n"

process = subprocess.Popen(
    ["python", "battleship.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

stdout, stderr = process.communicate(input=input_str)

print("----- OUTPUT -----")
print(stdout)

if stderr:
    print("----- ERRORS -----")
    print(stderr)
