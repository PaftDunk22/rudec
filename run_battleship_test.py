import subprocess

# The sequence of inputs you want to send
inputs = [
    "6x6:310312/131221:3123",  # the URL prompt
    "3",    # first choice
    "5,6",  # row, col
    "R",    # direction
    "0"     # exit
]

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

# Join inputs with newline characters to simulate Enter key
input_str = "\n".join(inputs) + "\n"

# Run battleship.py and send the inputs
process = subprocess.Popen(
    ["python", "battleship.py"],  # or full path to your script
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Send inputs and get output
stdout, stderr = process.communicate(input=input_str)

# Print output
print("----- OUTPUT -----")
print(stdout)

if stderr:
    print("----- ERRORS -----")
    print(stderr)
