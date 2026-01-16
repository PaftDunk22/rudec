import subprocess

inputs = [
    "6x6:310312/131221:3123", #url for rule/ships
    "3",    #predetermined move
    "5,6",  # location => row,col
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

#this last input will be the one used, ones above are redundant/can be used as other examples

inputs = [
"10x10:2150050421/0232332122:41234",
"5",
"2,3",
"3",
"3,10",
"R",
"3",
"5,1",
"U",
"3",
"5,6",
"D",
"3",
"9,9",
"R",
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

print("output:")
print(stdout)

if stderr:
    print("errors:")
    print(stderr)

