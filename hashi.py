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
                to_be_grid.append( [" ",[]] )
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

def cant_cross_bridge(direction,element):
    if (direction in left_right_dirs):
        if(element in up_down_bridge):
            return True
    else:
        if(element in left_right_bridge):
            return True
    
    return False

def count_neighbor(grid):
    for row in range(n):
        for col in range(n):
            x=[]
            if(grid[row][col][0] in numbers):
                for dir in cardinal_dirs:
                    for i in range(1,n):
                        spot = i*dir[0], i*dir[1]
                        nr,nc = row+spot[0],col+spot[1]
                        if(is_in_bounds(nr,nc)):
                            # the or () should be ignoring brdges that dont allign with dir movement ,eg. if UD then only allow | and ||
                            if(cant_cross_bridge(dir,grid[nr][nc])):
                                break
                            if(grid[nr][nc][0] in numbers):
                                x.append( [grid[nr][nc][0],(nr,nc),0] )
                                break
            grid[row][col][1]=x
        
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
    print("el and its neighbor", element,neighbors)

    if(2*neighbors == element[0]):
        bridge(element,2)

    if(2*neighbors - 1 == (element[0]) and (element[0]%2==1)):
        bridge(element,1)

def start_end_to_coords(start,end):

    coords = []

    row_diff = abs(end[0] - start[0])
    col_diff = abs(end[1] - start[1])

    diffs = (row_diff,col_diff)

    x = min(start[0],end[0])
    y = min(start[1],end[1])

    for i in range(1,max(diffs)):
        if(row_diff==0):
            coords.append((x,y+i))
        else:
            coords.append((x+i,y))

    return coords

def draw_connection(start,end,val,direction):

    if(val == 1 ):
        shape = direction[0]
    else:
        shape = direction[1]

    print("shape for that", shape)

    coords = start_end_to_coords(start,end)
    print("TEST: coords for start, end", coords, start , end)

    for coord in coords:
        grid[coord[0]][coord[1]][0] = shape

def draw_bridges(grid):
    for row in range(n):
        for col in range(n):
            element = grid[row][col]
            print("THIS IS EL", element)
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
                    print("neighbor, start, end , val , dir",start, end, val, direction)
                    if(val!=0):
                        draw_connection(start,end,val,direction)

url = "10x10:g2a32c4c3b1a3a4a3k2q1b5b5a4b3c2d1e1a1b1a4a4a2b4a3"

left_right_bridge = ["-","="]
up_down_bridge = ["|","‖"]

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