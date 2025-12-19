letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = [1,2,3,4,5,6,7,8,9]

left_dir  = ((0,-1),)
right_dir = ((0,1),)
up_dir    = ((-1,0),)
down_dir  = ((1,0),)

up_down_dirs   = down_dir + up_dir
left_right_dirs = left_dir + right_dir
cardinal_dirs = up_down_dirs+left_right_dirs
diag_dirs = ((-1,-1), (-1,1), (1,-1), (1,1))


def parse_url(url_string):

    size_part, data_part = url_string.split(":", 1)
    n = int(size_part.split("x")[0])

    numbers = ["1","2","3","4","5","6","7","8","9"]

    print("N = ", n)


    to_be_grid = []

    for char in data_part:
        if char in(letters):
            for _ in range(letters.index(char) + 1):
                to_be_grid.append( [0,[]] )
        elif char in(numbers):
            to_be_grid.append( [int(char),[] ])

    grid = [to_be_grid[i:i+n] for i in range(0, len(to_be_grid), n)]

    return n,grid

def print_grid_num(grid):
    for row in grid:
        print(row)
    print()

def print_grid(grid):
    for row in grid:
        print(' '.join(str(cell[0]) for cell in row))
    print()

def is_in_bounds(r,c):
    return (0 <= r <n) and (0 <= c <n) 

def neighbors_for(element):
    return len(element[1])

def count_neighbor(grid):
    for row in range(n):
        for col in range(n):
            count = 0
            if(grid[row][col][0] in numbers):
                for dir in cardinal_dirs:
                    for i in range(1,n):
                        spot = i*dir[0], i*dir[1]
                        nr,nc = row+spot[0],col+spot[1]
                        if(is_in_bounds(nr,nc)):
                            if(grid[nr][nc][0] in numbers):
                                grid[row][col][1].append([grid[nr][nc][0],(nr,nc),0])
                                count+=1
                                break

                print(f" {grid[row][col][0]} at {row+1, col+1}, has {count} neighbors")

def print_status(grid):
    for row in grid:
        for cell in row:
            if(cell[0] in numbers):
                print(f"{cell[0]} has {cell[1]}")
    print()

def connect_guarantee(grid):
    for row in range(n):
        for col in range(n):
            if(grid[row][col][0] in numbers):
                connect(grid[row][col])
                
def bridge(element,val):
    neighbors = element[1]

    for neighbor in neighbors:
        neighbor[2] = val

def connect(element):
    neighbors = neighbors_for(element)

    if(2*neighbors == element[0]):
        bridge(element,2)

    if(2*neighbors - 1 == (element[0]) and (element[0]%2==1)):
        bridge(element,1)


## TO DO

## IMPLEMENT PROPER BRIDGE DRAWING, RN its looping over too much

def draw_connection(start,end,val,direction):
    if(val == 1 ):
        shape = direction[0]
    else:
        shape = direction[1]

    if (direction == left_right_bridge):
        i = start[0]
        for j in range(start[1],end[1]):
            if(val==1):
                grid[i][j][0] = direction[0]
            if(val==2):
                grid[i][j][0] = direction[1]
    else:
        j=start[1]
        for i in range(start[0],end[0]):
            if(val==1):
                grid[i][j][0] = direction[0]
            if(val==2):
                grid[i][j][0] = direction[1]

def draw_bridges(grid):
    for row in range(n):
        for col in range(n):
            element = grid[row][col]
            if(element[0] in numbers):
                neighbors = element[1]

                for neighbor in neighbors:
                    start = (row,col)
                    end = neighbor[1]
                    val = neighbor[2]
                    if(start[0] == end[0]):
                        direction = left_right_bridge
                    else:
                        direction = up_down_bridge

                    draw_connection(start,end,val,direction)

url = "10x10:g2a32c4c3b1a3a4a3k2q1b5b5a4b3c2d1e1a1b1a4a4a2b4a3"

left_right_bridge = ["-","="]
up_down_bridge = ["|","#"]

n,grid = parse_url(url)

print_grid(grid)

count_neighbor(grid)

print("1st status")

print_status(grid)
print_grid(grid)

connect_guarantee(grid)

print("2nd status")

print_status(grid)
print_grid(grid)

draw_bridges(grid)

print("at 0,8 should be -")
print(grid[0][8])

print_grid(grid)