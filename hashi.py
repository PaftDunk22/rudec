import copy

letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = [1,2,3,4,5,6,7,8]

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

    to_be_grid = []

    for char in data_part:
        if char in(letters):
            for _ in range(letters.index(char) + 1):
                to_be_grid.append( [" ",[]] )
        elif char in(numbers):
            to_be_grid.append( [int(char),[] ])

    grid = [to_be_grid[i:i+n] for i in range(0, len(to_be_grid), n)]

    return n,grid

def print_grid(grid):
    for row in grid:
        print(' '.join(str(cell[0]) for cell in row))
    print()

def is_in_bounds(r,c):
    return (0 <= r <n) and (0 <= c <n) 

def cant_cross_bridge(direction,element):
    if (direction in left_right_dirs):
        if(element in up_down_bridge):
            return True
    else:
        if(element in left_right_bridge):
            return True
    
    return False

def island_full_from_others(row,col,nr,nc):
    if(not get_island_state(nr,nc) == 0):
        return False
    
    for element in grid[row][col][1]:
        if(element[1]==(nr,nc) and element[2] !=0 ):
            return False
    return True

def count_neighbor(grid,row,col,hashi_state="start"):
    x=[]
    if(grid[row][col][0] in numbers):
        for dir in cardinal_dirs:
            for i in range(1,n):
                
                spot = i*dir[0], i*dir[1]
                nr,nc = row+spot[0],col+spot[1]

                if(not is_in_bounds(nr,nc) or cant_cross_bridge(dir,grid[nr][nc][0])):
                    break

                if(grid[nr][nc][0] in numbers):

                    if( island_full_from_others(row,col,nr,nc) or (grid[nr][nc][0] == 1 and grid[row][col][0] == 1) ):
                        break

                    val = 0
                    if(hashi_state == "developed"):
                        for element in grid[nr][nc][1]:
                            if(element[1] == (row,col)):
                                val = element[2]

                    x.append( [grid[nr][nc][0],(nr,nc),val] )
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
            count_neighbor(grid,row,col,hashi_state)
            if(grid[row][col][0] in numbers and get_island_state(row,col) != 0):
                connecting = connect(row,col)
                if(connecting=="impossible"):
                    return connecting

def get_island_state(row,col):
    element = grid[row][col]
    taken = 0
    for neighbor in element[1]:
        taken+=neighbor[2]
    
    return element[0]-taken

def generate_patterns(values,pattern,patterns,needed,length):
    if(sum(pattern) == needed and len(pattern) == length):
        patterns.append(pattern)
        return
    
    if(len(pattern)>length or not values):
        return

    for i in range(values[0]+1):
        generate_patterns(values[1:],pattern+[i],patterns,needed,length)

    return patterns

def get_overlap(res):
    n = len(res[0])
    final_pattern = [0 for _ in range(n)]
    for i in range(n):
        values = [p[i] for p in res]
        final_pattern[i] = min(values)
    
    return final_pattern

def connect(row,col,axis="connecting"):
    element= grid[row][col]
    
    needed = get_island_state(row,col)
    potential_fill = []
    potential_loc = []

    for neighbor in element[1]:
        nr,nc = neighbor[1]

        if(get_island_state(nr,nc)) == 0:
            continue

        y = min(2,get_island_state(nr,nc))

        if(grid[row][col][0] == 2 and grid[nr][nc][0] == 2):
            y=min(1,y)
        
        if(neighbor[2] == 1):
            needed+=1
            y+=1
            y=min(2,y)
        
        potential_loc.append(neighbor[1])
        potential_fill.append(y)

    patterns = generate_patterns(potential_fill,[],[],needed,len(potential_fill))

    if(patterns==[] or patterns is None):
        print(f"Impossible state, no patterns for {grid[row][col][0]} at  {row+1,col+1}")
        return "impossible"
    
    if(axis == "guessing"):
        return patterns,potential_loc

    guarantee = get_overlap(patterns)
    
    apply_pattern(row,col,potential_loc,guarantee)

def apply_pattern(row,col,loc,pattern):
    for i in range(len(pattern)):
        spot = loc[i]
        val = pattern[i]
        bridge(row,col,spot,val)

def bridge(row,col,spot,val):
    element = grid[row][col]
    r,c = spot
    neighbor_element = grid[r][c]

    for e in element[1]:
        if(e[1]== (r,c)):
            e[2]=max(e[2],val)

    for ne in neighbor_element[1]:
        if(ne[1]== (row,col)):
            ne[2]=max(ne[2],val)

    start = (row,col)
    if(start[0] == spot[0]):
        direction = left_right_bridge
    else:
        direction = up_down_bridge
    draw_connection(start,spot,val,direction)
    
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
    if(val==0):
        return

    if(val == 1 ):
        shape = direction[0]
    else:
        shape = direction[1]

    coords = start_end_to_coords(start,end)

    for coord in coords:
        grid[coord[0]][coord[1]][0] = shape

def find_all_islands(grid,axis="wout_print"):
    state = "done"
    islands = []
    if(axis=="with_print"):
        print("\nGoing through all islands:")
    for row in range(n):
        for col in range(n):
            if(grid[row][col][0] in numbers):
                spot=row,col
                islands.append(spot)
                if(get_island_state(row,col) !=0):
                    state="not_done"
                    if(axis=="with_print"):
                        print(f"Island {grid[row][col][0]} at {row+1,col+1} needs {get_island_state(row,col)} more", end="     ")
    
    return islands,state

def DFS(needs_visiting,visited):
    while (needs_visiting != []):
        x = needs_visiting.pop()
        visited.append(x)
        element = grid[x[0]][x[1]]
        for neighbors in element[1]:
            if(neighbors[1] not in visited and neighbors[2] >0 and neighbors[1] not in needs_visiting):
                needs_visiting.append(neighbors[1])

def isConnected(grid):
    visited = []
    all_islands,state = find_all_islands(grid)
    spot=all_islands[0]
    needs_visiting = [spot]

    DFS(needs_visiting,visited)

    print("\nVisited island:")
    for v in visited:
        r,c = v[0],v[1]
        print(f"{grid[r][c][0]} at location {r+1,c+1} ", end ="\t")

    if ( set(visited) == set(all_islands)):
        print("\n---GRID FULLY CONNECTED---")
        return "done"
    else:
        diff = set(all_islands) - set(visited)
        print("\n---GRID NOT FULLY CONNECTED---\nDid not visit:")
        for spot in diff:
            r,c = spot[0],spot[1]
            print(f" {grid[r][c][0]} at loc {r,c}", end="\t")
        print("\n")
        return "impossible"

def solve(grid):
    while True:
        old_grid = copy.deepcopy(grid)
        connecting_guarantee = connect_guarantee(grid)

        if (connecting_guarantee=="impossible"):
            return connecting_guarantee
        
        print("grid state:")
        print_grid(grid)

        if(old_grid != grid):
            continue

        islands,state = find_all_islands(grid,"with_print")

        if(state == "done"):
            res = isConnected(grid)
            return res
    
        print("\n ...Guessing...")
        for row in range(n):
            for col in range(n):
                if(grid[row][col][0] in numbers and get_island_state(row,col) != 0):
                    backup = copy.deepcopy(grid)
                    patterns,loc = connect(row,col,"guessing")
                    
                    for pattern in patterns:
                        print(f"Guessing {pattern}, for  {grid[row][col][0]} at {row+1,col+1} , loc: {loc}")
                        apply_pattern(row,col,loc,pattern)
                        
                        res = solve(grid)
                        if(res == "impossible"):
                            print(f"Wrong guess {pattern}, for  {grid[row][col][0]} at {row+1,col+1} , loc: {loc} ")

                            grid[:] = backup
                        
                        if res != "impossible":
                            return res

def setup_hashi(grid):
    global hashi_state
    for row in range(n):
        for col in range(n):
            count_neighbor(grid,row,col,hashi_state)

    hashi_state="developed"

url = "15x15:4b4j2a2c3a3c4a2j1h3a4zn5a4zr2r3a4a6b4m1b3a4e1g2b5e3a2a4g2a1c2"
url = "10x10:g2a32c4c3b1a3a4a3k2q1b5b5a4b3c2d1e1a1b1a4a4a2b4a3"
url = "15x15:3a5b3c1f2a2c4d2a23p2c3a2foa4b4a5a3a3c3oa2b2a1a2a6a3b4f5f3i2b2d2b3a5gj1a2d2b2c3d53f5d1e1j3"

left_right_bridge = ["-","="]
up_down_bridge = ["|","‖"]

hashi_state = "start"

n,grid = parse_url(url)
print("START")
print_grid(grid)

setup_hashi(grid)

solve(grid)