print("1 - take predefined nonogram")
print("2 - paste url from: https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/pattern.html#10x10")
print("3 - input by hand")

n=0
row_rules=[]
col_rules=[]
url = ""


while(True):
        
    mode=int(input("Choose option for inputting nonogram: "))

    if(mode==1): 
        url = "10x10:4.4/4.1/1/1/1.1/5/3.1/3.1.1.1/7.2/7.2/2.3/2.3/2.5/3.3.2/5/3.2/1.5/1/2.3/1.2"

    if(mode==2): 
        url = input("nonogram url: ")

    if(mode==1 or mode==2):
        n, row_rules, col_rules = parse_sgtatham_url(url)

    if(mode==3):
        n = int(input("Input size of nonogram: "))
        col_rules = [[] for _ in range(n)]
        row_rules = [[] for _ in range(n)]
        for i in range(n):
            rule_len = int(input(f"Length of rule for row {i+1}: "))
            for j in range(rule_len):
                x = int(input(f"Value {j+1} for row {i+1}: "))
                row_rules[i].append(x)

        for i in range(n):
            rule_len = int(input(f"Length of rule for col {i+1}: "))
            for j in range(rule_len):
                x = int(input(f"Value {j+1} for col {i+1}: "))
                col_rules[i].append(x)
    
    if(mode == 1 or mode==2 or mode==3): break