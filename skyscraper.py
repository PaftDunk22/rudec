def parse_url(url_string):
    size_part, data_part, predifined_moves = url_string.split(":", 2)
    n = int(size_part.split("x")[0])

    print("n,size,data,pre", n, size_part, data_part, predifined_moves)

    segments = data_part.split("/")
    segments = [[int(c) for c in s] for s in segments]

    col_rules = segments[0]
    row_rules = segments[1]

    col_rules_top = col_rules[:n]
    col_rules_bot = col_rules[n:]

    row_rules_left = row_rules[:n]
    row_rules_right = row_rules[n:]

    print("rl,rr,ct,cb,pre",row_rules_left,row_rules_right, col_rules_top,col_rules_bot,predifined_moves)

    letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    numbers = ["0","1","2","3","4","5","6","7","8","9"]

    grid = create_grid(n)

    to_be_grid = []

    for char in predifined_moves:
        if char in(letters):
            for _ in range(letters.index(char) + 1):
                to_be_grid.append(0)
        elif char in(numbers):
            to_be_grid.append(int(char))

    to_be_grid = to_be_grid[:n*n]

    grid = [to_be_grid[i:i+n] for i in range(0, len(to_be_grid), n)]

    rules = row_rules_left,row_rules_right,col_rules_top,col_rules_bot

    return n, rules, grid

def create_grid(n):
    return [[0 for _ in range(n)] for _ in range(n)]

def print_grid_num(grid):
    for row in grid:
        print(row)
    print()

def print_grid(grid):
    for row in grid:
        print(' '.join(str(cell) for cell in row))
    print()

def unpack_rules():
    row_rules_left,row_rules_right, col_rules_top,col_rules_bot = rules[0],rules[1],rules[2],rules[3]
    return row_rules_left,row_rules_right, col_rules_top,col_rules_bot

def print_grid_with_rules(grid):
    rowL,rowR,colT,colB = unpack_rules()

    print("\t", end="")
    for c in colT:
        print(c, end=" ")
    print()
    print("")
    for i in range(n):
        print(f"{rowL[i]}\t", end="")
        for cell in grid[i]:
            print(cell, end=" ")
        print("\t",rowR[i])
    print("")
    print("\t", end="")
    for c in colB:
        print(c, end=" ")

    print("")

def get_line(grid,data,axis="row"):
    if(axis=="row"):
        return grid[data][:n]
    else:
        return [grid[i][data] for i in range(n)]
    
def get_current_sight(pattern):
    current_sight = 1
    isSeen = None
    for i,val in enumerate(pattern):
        for x in range(i):
            isSeen = True
            if(val<pattern[x]):
                isSeen = False
                break
        if (isSeen == True):
            current_sight+=1

    return current_sight

def is_fistting_rule(pattern,rule):
    if(rule == 0):
        return True
    if(get_current_sight(pattern) == rule):
        return True
    else:
        return False

def min_max_pattern_sight(pattern):

    if(pattern == []):
        return 1,n
    else:
        current_sight=get_current_sight(pattern)
        return current_sight + ( 1 if max(pattern) != n else 0), current_sight + (n - max(pattern))

def reverse_min_max_pattern_sight(pattern):
    if(pattern == []):
        return 1,n
    else:
        current_sight=get_current_sight(pattern)
        return (2 if n - max(pattern) == 0 else 1 ), (1 + n - current_sight + ( 1 if max(pattern) != n else 0) )

def generate_pattern(pattern, patterns,current_line,rule1,rule2):
    
    if len(pattern) == n:
        reversed_pattern = list(reversed(pattern))
        if is_fistting_rule(pattern, rule1) and is_fistting_rule(reversed_pattern, rule2) and overlap_with_currentLine(pattern, current_line):
            patterns.append(pattern)
        return

    minP,maxP = min_max_pattern_sight(pattern)
    if(not overlap_with_currentLine(pattern,current_line) or ( not rule1 == 0 and (rule1 < minP or rule1 > maxP ) )):
        return
    
    r_minP,r_maxP = reverse_min_max_pattern_sight(pattern)
    if(not overlap_with_currentLine(pattern,current_line) or ( not rule2 == 0 and (rule2 < (r_minP) or rule2 > (r_maxP) ) )):
        return

    for i in range(1, n+1):
        if i not in pattern:
            generate_pattern(pattern + [i], patterns,current_line,rule1,rule2)

    return patterns

def overlap_with_currentLine(pattern,current_line):
    for i in range(len(pattern)):
        if(current_line[i] !=0):
            if(pattern[i] != current_line[i] ):
                return False
    return True

def apply_guarantee(patterns,current_line):

    final_pattern = current_line[:]

    if(patterns == []):
        return final_pattern

    for i in range(n):
        values = [p[i] for p in patterns]
        if ( (all (val == values[0] for val in values))):
                final_pattern[i] = values[0]
        
    return final_pattern

def apply_to_grid(grid,spot,pattern,axis="row"):
    if(axis=="row"):
        grid[spot][:n] = pattern
    else:
        for i in range(n):
            grid[i][spot] = pattern[i]

def is_line_solved(current_line):
    return all(val != 0 for val in current_line)

def copy_grid(grid):
    return [row[:] for row in grid]

def is_complete(grid):
    return all(all(cell != 0 for cell in row) for row in grid)

def apply_guarantees_and_give_patterns(grid):
    min_pattern = float('inf')
    axis = "None"
    spot = "None"
    lower_constraint_patterns = []

    for i in range(n):
            current_row_line = get_line(grid,i,axis="row")
            if(duplicate_in(current_row_line)):
                return "impossible"
            
            rL,rR = rowL[i],rowR[i]
            if(is_line_solved(current_row_line)):
                continue

            row_patterns = generate_pattern([],[],current_row_line,rL,rR)

            if(row_patterns == []):
                return "impossible"
            
            row_length = len(row_patterns)
            
            if( row_length <  min_pattern  and not is_line_solved(current_row_line)):
                min_pattern = row_length
                spot = i
                axis = "row"
                lower_constraint_patterns = row_patterns
     
            row_pattern = apply_guarantee(row_patterns,current_row_line)
            apply_to_grid(grid,i,row_pattern)

    for i in range(n):    
            current_col_line = get_line(grid,i,axis="col")

            if(duplicate_in(current_col_line)):
                return "impossible"
            
            cT,cB = colT[i],colB[i]
            if(is_line_solved(current_row_line)):
                continue

            col_patterns = generate_pattern([],[],current_col_line,cT,cB)

            if(col_patterns == []):
                return "impossible"
            
            col_length = len(col_patterns)

            if (col_length < min_pattern  and not is_line_solved(current_col_line) ):
                min_pattern = col_length
                spot = i
                axis = "col"
                lower_constraint_patterns = col_patterns
    
            col_pattern = apply_guarantee(col_patterns,current_col_line)
            apply_to_grid(grid,i,col_pattern,"col")

    return spot,axis,lower_constraint_patterns

def duplicate_in(pattern):
    status = [0 for _ in range(n+1)]
    for i in range(n):
        status[pattern[i]]+=1
        if(status[pattern[i]] > 1 and pattern[i] !=0):
            return True
    return False

def duplicate_numbers(grid):
    for i in range(n):
        current_row_line = get_line(grid,i,"row")
        current_col_line = get_line(grid,i,"col")

        if(duplicate_in(current_row_line) or duplicate_in(current_col_line)):
            return True
    return False

def solve(grid):
    while True:

        old_grid = copy_grid(grid)

        get_assumption = apply_guarantees_and_give_patterns(grid)

        if(is_complete(grid)):
            if(duplicate_numbers(grid)):
                return "impossible"
            print("SOLVED:")
            print_grid_with_rules(grid)
            return grid

        if get_assumption == "impossible":
            return "impossible"
        spot, axis, patterns = get_assumption
        
        if grid != old_grid:
            continue
        
        print("State after deterministic:")
        print_grid_with_rules(grid)

        print("ASSUMING PATTERN...")

        potential_patterns = patterns

        for pattern in potential_patterns:
            backup = copy_grid(grid)
            
            print(f"Guessing {pattern} at {axis} {spot+1}")

            apply_to_grid(grid,spot,pattern,axis)

            result = solve(grid)

            if(result == "impossible"):
                print(f"Wrong guess {pattern} at {axis} {spot+1}")
                grid = backup
            if result != "impossible":
                return result

        return result

#url = "5x5:3214212223/3233123123:y"
#url = "6x6:422125233421/422313332221:a3d2i6s"
#url= "4x4:33212132/42121242:p"
#url = "6x6:340300014300/250400300202:u2n"
#url = "6x6:030410300000/030240002320:ffc2bffd2a"
#url="6x6:034000000040/252002100200:fffb1ce1f"

url="4x4:33000023/00010000:dddd"
url = "6x6:002005002040/053003400300:j6i3u"

n,rules,grid = parse_url(url)
rowL,rowR,colT,colB = unpack_rules()

print("Start state:")
print_grid_with_rules(grid)

solve(grid)


