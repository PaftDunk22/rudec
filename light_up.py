import copy
from urllib.parse import unquote

def parse_sgtatham_url(url_string):

    letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    numbers = ["0","1","2","3","4"]

    url_string = unquote(url_string)

    if "#" in url_string:
        url_string = url_string.split("#", 1)[1]

    size_part, data_part = url_string.split(":", 1)
    n = int(size_part.split("x")[0])

    to_be_grid = []

    for char in data_part:
        if char in(letters):
            to_be_grid += (["."] * (letters.index(char) + 1) )
        elif char in(numbers):
            to_be_grid.append(char)
        else:
            to_be_grid.append("w")

    grid = [to_be_grid[i:i+n] for i in range(0, len(to_be_grid), n)]

    return n, grid

def create_grid(n):
    return [['.' for _ in range(n)] for _ in range(n)]

def print_grid_num(grid):
    for row in grid:
        print(row)
    print()

def print_grid(grid):
    for row in grid:
        print(' '.join('#' if cell == 'w' else cell for cell in row))
    print()

def place_L(r, c, grid):

    grid[r][c] = "L"

    for cdr, cdc in cardinal_dir:
        nr, nc = r + cdr, c + cdc
        while is_in_bounds(nr,nc) and grid[nr][nc] not in place_limit:
            grid[nr][nc] = "+"
            nr += cdr
            nc += cdc

def is_guaranteed_L(r, c, grid):

    for cdr, cdc in cardinal_dir:
        nr, nc = r + cdr, c + cdc

        while is_in_bounds(nr,nc):
            cell = grid[nr][nc]
            if cell in place_limit:
                break
            if cell == ".":
                return False
            nr += cdr
            nc += cdc

    return True

def check_x_and_guaranteed_L(grid):
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if(val=="x"):
                result = process_x(r, c, grid)
                if result == "impossible":
                    return "impossible"
            elif(val=="."):
                if(is_guaranteed_L(r,c,grid)):
                    place_L(r, c, grid)


def process_x(r, c, grid):
    possible = []

    for dr, dc in cardinal_dir:
        nr, nc = r + dr, c + dc
        while is_in_bounds(nr, nc) and grid[nr][nc] not in place_limit:
            if grid[nr][nc] == ".":
                possible.append((nr, nc))
                if len(possible) > 1:
                    return
            nr += dr
            nc += dc

    if not possible:
        return "impossible"
    if len(possible) == 1:
        place_L(*possible[0], grid)


def is_in_bounds(r,c):
    return 0 <= r < rows and 0 <= c < cols
                                
def mark_numbers(grid):

    def is_in_bounds_and_free(r, c, grid):
        return is_in_bounds(r,c) and grid[r][c] not in ["0","1","2","3","4","w","+"]

    for r, row in enumerate(grid):
        for c, val in enumerate(row):

            if val == "4":
                for cdr, cdc in cardinal_dir:
                    nr, nc = r + cdr, c + cdc
                    place_L(nr,nc,grid)

            elif val == "0":
                for cdr, cdc in cardinal_dir:
                    nr, nc = r + cdr, c + cdc
                    if is_in_bounds_and_free(nr, nc, grid):
                        grid[nr][nc] = "x"

            elif val == "3":
                for ddr, ddc in diagonal_dir:
                    nr, nc = r + ddr, c + ddc
                    if is_in_bounds_and_free(nr, nc, grid):
                        grid[nr][nc] = "x"
            
            elif val in ("1", "2"):
                available_cardinals = [
                    (cdr, cdc)
                    for cdr, cdc in cardinal_dir
                    if is_in_bounds_and_free(r + cdr, c + cdc, grid)
                ]

                if len(available_cardinals) == int(val) + 1:
                    for ddr, ddc in diagonal_dir:
                        diag_cardinals = diag_to_cardinals[(ddr, ddc)]
                        count = sum(1 for d in diag_cardinals if d in available_cardinals)
                        if count == 2:
                            nr, nc = r + ddr, c + ddc
                            if is_in_bounds_and_free(nr, nc, grid):
                                grid[nr][nc] = "x"


def place_lights_for_numbers(grid):

    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val in ["1","2","3"]:
                empty_spots = []
                lights_already = 0

                for cdr, cdc in cardinal_dir:
                    nr, nc = r + cdr, c + cdc
                    if is_in_bounds(nr,nc):
                        cell = grid[nr][nc]
                        if cell == ".":
                            empty_spots.append((nr, nc))
                        elif cell == "L":
                            lights_already += 1

                remaining = int(val) - lights_already

                if remaining > len(empty_spots) or lights_already > int(val):
                    return "impossible"

                if remaining > 0 and remaining == len(empty_spots):
                    for nr, nc in empty_spots:
                        place_L(nr, nc, grid)

                elif lights_already == int(val):
                    for cdr, cdc in cardinal_dir:
                        nr, nc = r + cdr, c + cdc
                        if is_in_bounds(nr,nc) and grid[nr][nc] == ".":
                            grid[nr][nc] = "x"


def solve_grid(grid):
    while True:
        prev_grid = [row[:] for row in grid]

        mark_numbers(grid)

        for step in (place_lights_for_numbers, check_x_and_guaranteed_L):
            result = step(grid)
            if result == "impossible":
                return result
            
        print("grid:")
        print_grid(grid)

        if grid != prev_grid:
            continue  


        if all(cell != "." for row in grid for cell in row):
            print("Solved:")
            print_grid(grid)
            return True

        for r, row in enumerate(grid):
            for c, val in enumerate(row):
                if val == ".":
                    print(f"\nguess L at ({r},{c})")
                    backup = [row[:] for row in grid]

                    place_L(r, c, grid)

                    result = solve_grid(grid)

                    if result == "impossible":
                        
                        print(f"wrong guess at ({r},{c}), mark as x")
                        grid[:] = [row[:] for row in backup]
                        grid[r][c] = "x"
                        
                        return solve_grid(grid)

                    return result

cardinal_dir=[[0,-1],[1,0],[0,1],[-1,0]]
diagonal_dir = [[-1,-1],[-1,1],[1,-1],[1,1]]
diag_to_cardinals = {
    (-1,-1): [(0,-1), (-1,0)],
    (-1,1): [(0,1), (-1,0)],
    (1,-1): [(0,-1), (1,0)],
    (1,1): [(0,1), (1,0)],
}

place_limit = ["0","1","2","3","4","w","L"]

#url: https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/lightup.html#14x14:f0bBaBb00BbBBbBh2Bd2Ba2e1a11cBa0j1i0cBaBb2Bc1a1Ba2b2aBBa1c1BbBa3cBi1j1aBcBBaBe0a1BdB2h0b21b1B0bBaBbBf

url = input("Light up url: ")

n, grid = parse_sgtatham_url(url)
rows, cols = len(grid), len(grid[0])

solve_grid(grid)

