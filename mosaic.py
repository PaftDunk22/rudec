from urllib.parse import unquote

def parse_sgtatham_url(url_string):

    letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    numbers = ["0","1","2","3","4","5","6","7","8","9"]

    url_string = unquote(url_string)

    if "#" in url_string:
        url_string = url_string.split("#", 1)[1]

    size_part, data_part = url_string.split(":", 1)
    n = int(size_part.split("x")[0])

    to_be_grid = []

    for char in data_part:
        if char in(letters):
            for _ in range(letters.index(char) + 1):
                to_be_grid.append(["-1", "."])
        elif char in(numbers):
            to_be_grid.append([char,"."])

    grid = [to_be_grid[i:i+n] for i in range(0, len(to_be_grid), n)]

    return n, grid

def print_grid_num(grid):
    for row in grid:
        print(row)
    print()

def print_grid(grid):
    for r in range(n):
        for c in range(n):
            val ,fill = grid[r][c][0],grid[r][c][1]
            if(val in numbers):
                cell = val if fill == "." else val+fill
            else:
                cell=fill
            print(f"{cell:^4}",end="")
        print()
    print()

def check_availabe_spaces(r,c,grid):
    empty = filled = total = 0
    for dir in all_spaces:
        nr,nc = r+dir[0],c+dir[1]
        if is_in_bounds(nr,nc):
            total+=1
            val = grid[nr][nc][1]
            if(val == "-"):
                empty+=1
            elif(val == "x"):
                filled+=1
    
    return empty,filled,total

def discover_rule(grid):
    for r in range (n):
        for c in range (n):
            for dir in all_dir:
                nr,nc = r+dir[0], c+ dir[1]
                if(is_in_bounds(nr,nc) and grid[r][c][0] in numbers and grid[nr][nc][0] in numbers):
                    value_diff = int( grid[r][c][0] )- int( grid[nr][nc][0] )
                    discovery_fill(r,c,value_diff,dir)
                

def discovery_fill(r,c,value_diff,dir):
    for move_dir,check_dir in dir_to_spaces:
        empty = filled = available = unavailable = 0
        if(move_dir==dir):
            for dirs in check_dir:   
                nr,nc = r+dirs[0], c+dirs[1]
                if(is_in_bounds(nr,nc)):
                    val = grid[nr][nc][1]
                    if(val == "-"):
                        empty+=1
                    elif(val == 'x'):
                        filled+=1
                    else:
                        available+=1
                else:
                    unavailable +=1

            if( ( (unavailable==3 and dir in cardinal_dir) or (unavailable==5 and dir in diagonal_dir) ) and value_diff==0 ):
                mark_unavailable_neighbors(r,c,dir,grid)
            
            for dirs in check_dir:
                nr,nc = r+dirs[0], c+dirs[1]
                if(is_in_bounds(nr,nc)):
                    if(value_diff<0):
                        if(abs(value_diff) -filled == available and grid[nr][nc][1] !="-"):
                            grid[nr][nc][1] = "x"     
                    else:
                        if(not (dir in diagonal_dir and unavailable>2)):
                            if(abs(value_diff) -empty == available and grid[nr][nc][1] !="x"):
                                grid[nr][nc][1] = "-"

def mark_unavailable_neighbors(r, c, dir, grid):
    for check_dir,move_dir in opposite_dir_to_spaces:
        if(dir==check_dir):
            for dirs in move_dir:
                nr,nc = r+dirs[0], c+dirs[1]
                if(is_in_bounds(nr,nc)):
                    grid[nr][nc][1] = "-"

def fill_guarantee_and_mark_empty(grid):
    for r in range (n): 
        for c in range (n): 
            if grid[r][c][0] not in numbers: 
                continue

            empty,filled,total = check_availabe_spaces(r,c,grid) 
            value =int( grid[r][c][0] )

            if(value == total-empty): 
                mark_fill(r,c,grid)

            if(value == filled): 
                mark_empty(r,c,grid)

            if((filled>value) or ( (total-empty) < value )):
                return "impossible"  

def mark_fill(r,c,grid):
    for dir in all_spaces:
        nr,nc = r+dir[0],c+dir[1]
        if is_in_bounds(nr,nc):
            val = grid[nr][nc][1]
            if(val !="-"):
                grid[nr][nc][1] = "x"

def mark_empty(r,c,grid):
    for dir in all_spaces:
        nr,nc = r+dir[0],c+dir[1]
        if is_in_bounds(nr,nc):
            val = grid[nr][nc][1]
            if(val !="x"):
                grid[nr][nc][1] = "-"

def is_in_bounds(r,c):
    return 0 <= r < n and 0 <= c < n

def copy_grid(grid):
    return [[cell.copy() for cell in row] for row in grid]

def solve_grid(grid):
    while True:
        prev_grid = copy_grid(grid)

        result = fill_guarantee_and_mark_empty(grid)
        if result == "impossible":
                return result
        
        print("after f guarantee and m empty")
        print_grid(grid)

        discover_rule(grid)
        print("after discover")
        print_grid(grid)

        if grid != prev_grid:
            continue

        if (isGridSolved(grid)):
            print("Solved:")
            print_grid(grid)
            return True 

        for r in range(n):
            for c in range(n):
                if grid[r][c][1] == ".":
                    print(f"\nguess x at ({r},{c})")
                    backup = copy_grid(grid)

                    grid[r][c][1] = "x"

                    result = solve_grid(grid)

                    if result == "impossible":
                        
                        print(f"wrong guess at ({r},{c}), mark as -")
                        grid = backup
                        grid[r][c][1] = "-"
                        
                        return solve_grid(grid)

                    return result

def isGridSolved(grid):
    for r in range (n):
        for c in range (n):
            if(grid[r][c][1] == "."):
                return False
            
    return True

cardinal_dir=[[0,-1],[1,0],[0,1],[-1,0]]
diagonal_dir = [[-1,-1],[-1,1],[1,-1],[1,1]]
dir_to_spaces = [
    [[-1, 0], [[-2, 0], [-2, -1], [-2, 1]]],
    [[0, 1], [[0, 2], [-1, 2], [1, 2]]],
    [[1, 0], [[2, 0], [2, -1], [2, 1]]],
    [[0, -1], [[0,-2], [-1, -2], [1, -2]]],
    [[-1,-1], [[0,-2],[-1,-2],[-2,-2],[-2,-1],[-2,0]]],
    [[-1,1], [[-2,0],[-2,1],[-2,2],[-1,2],[0,2]]],
    [[1,1], [[0,2],[1,2],[2,2],[2,1],[2,0]]],
    [[1,-1], [[0,-2],[1,-2],[2,-2],[2,-1],[2,0]]]
]
opposite_dir_to_spaces = [
    [[1, 0], [[-1, 0], [-1, -1], [-1, 1]]],
    [[0, -1], [[0, 1], [-1, 1], [1, 1]]],
    [[-1, 0], [[1, 0], [1, -1], [1, 1]]],
    [[0, 1], [[0, -1], [-1, -1], [1, -1]]],
    [[-1, 1], [[-1, -1], [0, -1], [1, -1], [1, 0], [1, 1]]],
    [[-1, -1], [[-1, 1], [0, 1], [1, 1], [1, 0], [1, -1]]],
    [[1, -1], [[1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]]],
    [[1, 1], [[-1, -1], [0, -1], [1, -1], [-1, 0], [-1, 1]]]
]

all_dir = cardinal_dir+diagonal_dir
all_spaces = all_dir + [[0,0]]

numbers = ["0","1","2","3","4","5","6","7","8","9"]

#url = https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/mosaic.html#5x5:a5f9b347d6a1a3b
#url = https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/mosaic.html#5x5:a433d6a146a435a5a3d
#url = https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/mosaic.html#5x5:332b3435a3a564b5b4c2
#url = https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/mosaic.html#15x15:b53a4a2a4b33b6544a433b74c534b4a2b5a31b13a644a4a5a5a33136b33a5a66523a45b33c57a34a4a443a33a35a3a43334a4c364b42d4a2a46c4b444a4b6b22a4c3444b6333a45a44a55b7c5555b4a678a54a6c6c57a7a2344a4322a34b2
#url = https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/mosaic.html#10x10:2a334e2e634a3331b3c2g0a2b54b21a1a55a4c3a3a331b44c342a45a3333a4b4b23b4a3b

url = input("mosaic url: ")
grid_states=[]
n, grid = parse_sgtatham_url(url)

print("size: ", n, "x", n)

print_grid(grid)

solve_grid(grid)

