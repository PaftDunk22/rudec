import copy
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
    for dir in all_dir:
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
            for dir in cardinal_and_diagonal_dir:
                nr,nc = r+dir[0], c+ dir[1]
                if(is_in_bounds(nr,nc) and grid[r][c][0] in numbers and grid[nr][nc][0] in numbers):
                    value_diff = int( grid[r][c][0] )- int( grid[nr][nc][0] )
                    # and abs(value_diff) <4 -< MYB ADD THAT CHECK
                    if(value_diff!=0):
                        discovery_fill(r,c,value_diff,dir)
                

def discovery_fill(r,c,value_diff,dir):
    for move_dir,check_dir in dir_to_space:
        empty = filled = available=0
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
            
            for dirs in check_dir:
                nr,nc = r+dirs[0], c+dirs[1]
                if(is_in_bounds(nr,nc)):
                    if(value_diff<0):
                        if(abs(value_diff) -filled == available and grid[nr][nc][1] !="-"):
                            grid[nr][nc][1] = "x"
                        elif(value_diff==filled and grid[nr][nc][1] !="x"):
                            grid[nr][nc][1] = "-"       
                    else:
                        if(abs(value_diff) -empty == available and grid[nr][nc][1] !="x"):
                            grid[nr][nc][1] = "-"

def fill_guarantee_and_mark_empty(grid):
    for r in range (n):
        for c in range (n):
            empty,filled,total = check_availabe_spaces(r,c,grid)
            value =int( grid[r][c][0] )

            if(value == total-empty):
                mark_fill(r,c,grid)
            if(value == filled):
                mark_empty(r,c,grid)
            
def mark_fill(r,c,grid):
    for dir in all_dir:
        nr,nc = r+dir[0],c+dir[1]
        if is_in_bounds(nr,nc):
            val = grid[nr][nc][1]
            if(val !="-"):
                grid[nr][nc][1] = "x"

def mark_empty(r,c,grid):
    for dir in all_dir:
        nr,nc = r+dir[0],c+dir[1]
        if is_in_bounds(nr,nc):
            val = grid[nr][nc][1]
            if(val !="x"):
                grid[nr][nc][1] = "-"

def is_in_bounds(r,c):
    return 0 <= r < n and 0 <= c < n

import copy

def solve_grid(grid):
    while True:
        old_grid = copy.deepcopy(grid)
        #fill_guarantee_and_mark_empty(grid)
        discover_rule(grid)
        print_grid(grid)
        if grid == old_grid:
            break 


cardinal_dir=[[0,-1],[1,0],[0,1],[-1,0]]
diagonal_dir = [[-1,-1],[-1,1],[1,-1],[1,1]]
cardinal_and_diagonal_dir = cardinal_dir+diagonal_dir
dir_to_space = [
    [[-1,-1], [[0,-2],[-1,-2],[-2,-2],[-2,-1],[-2,0]]],
    [[-1,1], [[-2,0],[-2,1],[-2,2],[-1,2],[0,2]]],
    [[1,1], [[0,2],[1,2],[2,2],[2,1],[2,0]]],
    [[1,-1], [[0,-2],[1,-2],[2,-2],[2,-1],[2,0]]],
]

all_dir = cardinal_dir+diagonal_dir + [[0,0]]

numbers = ["0","1","2","3","4","5","6","7","8","9"]

#url: https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/mosaic.html#5x5:a5f9b347d6a1a3b
#url = https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/mosaic.html#5x5:a433d6a146a435a5a3d

url = input("mosaic url: ")

n, grid = parse_sgtatham_url(url)

print("size: ", n, "x", n)

print_grid(grid)

solve_grid(grid)

