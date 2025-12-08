from urllib.parse import unquote

ship_lengths_on_board = []
left_dir  = ((0,-1),)
right_dir = ((0,1),)
up_dir    = ((-1,0),)
down_dir  = ((1,0),)

up_down_dirs   = down_dir + up_dir
left_right_dirs = left_dir + right_dir
cardinal_dirs = up_down_dirs+left_right_dirs
diag_dirs = ((-1,-1), (-1,1), (1,-1), (1,1))

ship_parts = [
[5,"sea","N","~",[]], 
[4,"fil","N","#",diag_dirs],
[3,"fin","L","<",diag_dirs+left_dir+up_down_dirs], 
[3,"fin","U","^",diag_dirs+up_dir+left_right_dirs], 
[3,"fin","R",">",diag_dirs+right_dir+up_down_dirs], 
[3,"fin","D","v",diag_dirs+down_dir+left_right_dirs], 
[2,"mid","LR","=",diag_dirs+up_down_dirs], 
[2,"mid","UD","|",diag_dirs+left_right_dirs], 
[1,"one","N","O",diag_dirs+up_down_dirs+left_right_dirs],
]

horizontal_ship = ["<","=",">"]
vertical_ship = ["^","|","v"]

def parse_url(url_string):
    
    url_string = unquote(url_string)

    if "#" in url_string:
        url_string = url_string.split("#", 1)[1]

    size_part, data_part, ship_part = url_string.split(":", 2)
    n = int(size_part.split("x")[0])

    segments = data_part.split("/")

    col_rules = segments[0]

    row_rules = segments[1]

    highest_value_ship = int(ship_part[0])

    ship_rules=[]

    for val in ship_part[1:]:
        ship_rules.append([highest_value_ship,int(val)])
        highest_value_ship-=1

    return n, row_rules, col_rules, ship_rules

def create_grid(n):
    return [["." for _ in range(n)] for _ in range(n)]

def print_grid_num(grid):
    for row in grid:
        print(row)
    print()

def print_grid(grid):
    for row in grid:
        print(' '.join(str(cell) for cell in row))
    print()

def insert_predetermined(grid):
    while True:
        print("Insert predetermined moves, choose ship piece or empty spot,then location, then direction")
        val = int(input("0 to exit, 1 for one piece, 2 for mid piece, 3 for final piece,4 for unknown fill, 5 for empty spot (sea): "))

        if(val == 0):
            break

        row, col = (int(x) - 1 for x in input("Enter row and column in format (r,c): ").split(","))

        print("r,c: ",row , col)

        direction = "N"
        if(val !=1 and val !=5):
            direction = input("Input direction of piece, mid part can be LR(left-right) or UD(up-down), final part can be L U R or D: ")

        for part in ship_parts:
            if(part[0] == val and part[2] == direction):
                    place_ship_piece(grid,row,col,part)

def is_in_bounds(r,c):
    return 0 <= r < n and 0 <= c < n

def place_ship_piece(grid,r,c,part=ship_parts[1]):

    sea_fill = part[4]

    if(grid[r][c] != "~"):
        grid[r][c] = part[3]
        for spot in sea_fill:
            nr,nc = (spot[0]+r),(spot[1] + c)

            if(is_in_bounds(nr,nc)):
                if(grid[nr][nc] in ship_piece):
                    return "impossible"
                else:
                    grid[nr][nc] = "~"

def place_sea(grid,r,c):
    if(grid[r][c] not in ship_piece):
        grid[r][c] = "~"

def fill_guarantee_and_mark_empty(grid, rules, axis='row'):
    for i, rule in enumerate(rules):
        if axis == 'row':
            current_line = grid[i]
        else:
            current_line = [grid[j][i] for j in range(n)]
    
        filled = sea = empty =0
        rule = int(rule)

        for val in current_line:
            if(val in ship_piece):
                filled+=1
            elif(val=="~"):
                sea+=1
            else:
                empty+=1

        if(rule-filled==empty):
            fill_guarantee(i,axis,grid)
        if(filled==rule):
            fill_empty(i,axis,grid)
        if(rule-filled>empty or filled>rule):
            return "impossible"
        
def fill_guarantee(spot,axis,grid):
    for i in range (n):
        if(axis=="row"):
            place_ship_piece(grid,spot,i)
        else:
            place_ship_piece(grid,i,spot)

def fill_empty(spot,axis,grid):
    for i in range (n):
        if(axis=="row"):
            place_sea(grid,spot,i)
        else:
            place_sea(grid,i,spot)

def copy_grid(grid):
    return [row[:] for row in grid]

def get_list_from_ship_lengths(ships):
    ship_rules = []
    for ship,length in ships:
        for i in range(length):
            ship_rules.append(ship)

    return ship_rules
        
def finalize_ships(grid):
    for row in range(n):
        for col in range(n):
            count = 1
            ship_part = []
            direction = (0,0)
            ship_orientation = vertical_ship
            val = grid[row][col]
            if(val == "#"):
                for dir in cardinal_dirs:
                    nr,nc = (dir[0]+row),(dir[1] + col)
                    if(is_in_bounds(nr,nc) and grid[nr][nc] in ship_piece):
                        direction = dir
                        if(direction in left_right_dirs):
                            ship_orientation = horizontal_ship
                        part = (nr,nc)
                if(direction != (0,0)):
                    for i in range(n):
                        space = ((direction[0]*i),(direction[1]*i))
                        nr,nc = (space[0]+row),(space[1] + col)

                        if(is_in_bounds(nr,nc) and grid[nr][nc] in ship_piece):
                            count+=1
                            part = (nr,nc)
                            ship_part.append(part)
                        else:
                            break

                if(count==1):
                    grid[row][col] = "O"
            if(count>1):
                fin1=ship_part[0]
                fin2=ship_part[-1]
                ship_part.pop(0)
                ship_part.pop()

                nr,nc = fin1
                grid[nr][nc] = ship_orientation[0]

                nr,nc = fin2
                grid[nr][nc] = ship_orientation[2]

                for part in ship_part:
                    nr,nc = part
                    grid[nr][nc] = ship_orientation[1]


def get_ship_length(grid, r, c, visited):
    cells = [(r,c)]

    dr = dc = 0
    for cdr, cdc in cardinal_dirs:
        nr, nc = r + cdr, c + cdc
        if (is_in_bounds(nr, nc) and grid[nr][nc] in ship_piece):
            dr, dc = cdr, cdc
            break

    if dr == dc == 0:
        return 1, cells

    r_move, c_move = r + dr, c + dc
    while (is_in_bounds(r_move, c_move) and grid[r_move][c_move] in ship_piece):
        cells.append((r_move,c_move))
        r_move += dr
        c_move += dc

    return len(cells), cells

def ship_length_match(grid):
    visited = [[False]*n for _ in range(n)]
    actual = []

    for row in range(n):
        for col in range(n):
            if grid[row][col] in ship_piece and not visited[row][col]:

                length, cells = get_ship_length(grid, row, col, visited)
                actual.append(length)

                for r, c in cells:
                    visited[r][c] = True

    actual.sort(reverse=True)

    print("actual ships:", actual)
    print("needed_ships:", needed_ships)

    return actual == needed_ships

def print_grid_with_rules(grid, row_rules, col_rules):

    print("\t", end="")
    for c in col_rules:
        print(c, end=" ")
    print()
    for i in range(n):
        print(f"{row_rules[i]}\t", end="")
        for cell in grid[i]:
            print(cell, end=" ")
        print("")



def solve(grid):
    while True:
        old_grid = copy_grid(grid)

        result=fill_guarantee_and_mark_empty(grid, row_rules, axis='row')
        if result == "impossible":
            return result
        print("after row rule")
        print_grid(grid)
        result=fill_guarantee_and_mark_empty(grid, col_rules, axis='col')
        if result == "impossible":
            return result
        
        print("after colum rule")
        print_grid(grid)

        if grid != old_grid:
            continue 

        if(isSolved(grid)):
            if(not ship_length_match(grid)):
                return "impossible"
            print("SOLVED GRID:")
            finalize_ships(grid)
            print_grid_with_rules(grid,row_rules,col_rules)
            return True

        for i in range(n):
            for j in range(n):
                if(grid[i][j] == "."):
                    backup = copy_grid(grid)
                    print("guess x at r,c",i+1, j+1)

                    place_ship_piece(grid,i,j)
                    result = solve(grid)

                    if(result=="impossible"):
                        print("wrong guess, its sea at r,c",i+1, j+1)
                        grid = backup
                        place_sea(grid,i,j)
                        return solve(grid)

                    return result
                
                
def isSolved(grid):
    return all(cell != "." for row in grid for cell in row)

#url: 7x7:212311/221302:3123

ship_piece= ["<","^",">","v","=","|","x","#"]

url = input("battleship url: ")

n, row_rules, col_rules,ship_rules = parse_url(url)

needed_ships = get_list_from_ship_lengths(ship_rules)

grid = create_grid(n)

print("\nSize =", n , "x", n)
print("\nRow rules:")
for r in row_rules:
    print(r, end=" ")

print("\nColumn rules:")
for c in col_rules:
    print(c, end=" ")
print("\n----------------------------------------------------------")

print("\nShip rules:")
for s,v in ship_rules:
    print(f"there is {v} ships of length {s}")
print("\n----------------------------------------------------------")

insert_predetermined(grid)

print_grid(grid)

print("Solving:")
solve(grid)


