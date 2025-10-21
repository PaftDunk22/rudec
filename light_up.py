import copy
from urllib.parse import unquote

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
    rows, cols = len(grid), len(grid[0])

    place_limit = ["0","1","2","3","4","w","L"]
    
    # Place the L at the given spot
    grid[r][c] = "L"

    # For each cardinal direction
    for cdr, cdc in cardinal_dir:
        nr, nc = r + cdr, c + cdc
        # Keep moving in this direction until hitting a wall or number
        while 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] not in place_limit:
            grid[nr][nc] = "+"
            nr += cdr
            nc += cdc

def is_guaranteed_L(r, c, grid):
    rows, cols = len(grid), len(grid[0])
    place_limit = ["0","1","2","3","4","w","L"]  

    for cdr, cdc in cardinal_dir:
        nr, nc = r + cdr, c + cdc

        while 0 <= nr < rows and 0 <= nc < cols:
            cell = grid[nr][nc]
            if cell in place_limit:  # only block on walls/numbers/L
                break
            if cell == ".":  # found another empty spot → not guaranteed
                return False
            nr += cdr
            nc += cdc

    return True

def check_x(grid):
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if(val=="x"):
                process_x(r,c,grid)


def process_x(r, c, grid):
    rows, cols = len(grid), len(grid[0])
    place_limit = ["0","1","2","3","4","w","L"]

    possible_lights = []

    for cdr, cdc in cardinal_dir:
        nr, nc = r + cdr, c + cdc

        while 0 <= nr < rows and 0 <= nc < cols:
            cell = grid[nr][nc]
            if cell in place_limit:  # blocked
                break
            if cell == ".":  # found a potential light
                possible_lights.append((nr, nc))
            nr += cdr
            nc += cdc

    if len(possible_lights) == 0:
        # impossible to light this x
        return "impossible"
    elif len(possible_lights) == 1:
        # only one place can light it → forced light
        nr, nc = possible_lights[0]
        place_L(nr, nc, grid)

    # if more than one spot, do nothing
    return None



def mark_guarantee(grid):
    rows, cols = len(grid), len(grid[0])

    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            # available cardinal directions as offsets
            available_cardinals = []
            for cdr, cdc in cardinal_dir:
                nr, nc = r + cdr, c + cdc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] not in place_limit:
                    available_cardinals.append((cdr,cdc))

            # 4 → guaranteed
            if val == "4":
                for cdr, cdc in cardinal_dir:
                    nr, nc = r + cdr, c + cdc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] not in place_limit:
                        place_L(nr,nc,grid)

            # 0 → mark x in cardinals
            elif val == "0":
                for cdr, cdc in cardinal_dir:
                    nr, nc = r + cdr, c + cdc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] not in place_limit:
                        grid[nr][nc] = "x"

            # 3 → mark X in all diagonals
            elif val == "3":
                for ddr, ddc in diagonal_dir:
                    nr, nc = r + ddr, c + ddc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] not in place_limit:
                        grid[nr][nc] = "x"
            # 2 → mark X only if exactly 3 available cardinals, and diagonal touches 2 of them
            elif val == "2":
                if len(available_cardinals) == 3:   # must be exactly 3
                    for ddr, ddc in diagonal_dir:
                        diag_cardinals = diag_to_cardinals[(ddr,ddc)]
                        count = sum(1 for d in diag_cardinals if d in available_cardinals)
                        if count == 2:  # touches 2 of 3 available cardinals
                            nr, nc = r + ddr, c + ddc
                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] not in place_limit:
                                grid[nr][nc] = "X"

            # 1 → mark X only if exactly 2 available cardinals, and diagonal touches both
            elif val == "1":
                if len(available_cardinals) == 2:  # must be exactly 2
                    for ddr, ddc in diagonal_dir:
                        diag_cardinals = diag_to_cardinals[(ddr,ddc)]
                        count = sum(1 for d in diag_cardinals if d in available_cardinals)
                        if count == 2:  # touches both available cardinals
                            nr, nc = r + ddr, c + ddc
                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] not in place_limit:
                                grid[nr][nc] = "X"

def check_guarantee_L(grid):
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if(val=="."):
                if(is_guaranteed_L(r,c,grid)):
                    place_L(r, c, grid)

def place_lights_for_numbers(grid):
    rows, cols = len(grid), len(grid[0])

    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val in ["1","2","3"]:
                empty_spots = []
                lights_already = 0

                # Check cardinal directions
                for cdr, cdc in cardinal_dir:
                    nr, nc = r + cdr, c + cdc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        cell = grid[nr][nc]
                        if cell == ".":
                            empty_spots.append((nr, nc))
                        elif cell == "L":
                            lights_already += 1

                remaining = int(val) - lights_already

                # Place lights only if remaining empty spots exactly match remaining needed
                if remaining > 0 and remaining == len(empty_spots):
                    for nr, nc in empty_spots:
                        place_L(nr, nc, grid)

                # If number is now satisfied, block all other empty cardinal spots
                elif lights_already == int(val):
                    for cdr, cdc in cardinal_dir:
                        nr, nc = r + cdr, c + cdc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == ".":
                            grid[nr][nc] = "x"


def solve_grid(grid):
    changed = True
    while changed:
        # make a deep copy of the grid to compare after changes
        prev_grid = copy.deepcopy(grid)

        # 1. Mark guaranteed Xs around numbers
        mark_guarantee(grid)

        print("diagonal,4 and 0 rule")
        print_grid(grid)
        
        # 2. Place lights for numbers if spots match
        place_lights_for_numbers(grid)

        print("guarantee number L's")
        print_grid(grid)

        # 3. Place guaranteed Ls
        check_guarantee_L(grid)

        print("guarantee L's")
        print_grid(grid)

        # 4. check x's
        check_x(grid)

        print("check x's")
        print_grid(grid)
        
        # Check if any changes occurred
        changed = (grid != prev_grid)


def is_illegal_state(grid):
    """Return True if any 'x' is impossible to light."""
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == "x":
                result = process_x(r, c, grid)
                if result == "impossible":
                    return True
    return False

def solve_with_guess(grid):
    """Wrapper around solve_grid that adds guessing/backtracking."""
    # Run your normal deterministic logic first
    solve_grid(grid)

    # If solved (no '.' left)
    if all(cell != "." for row in grid for cell in row):
        print("✅ Puzzle solved deterministically or with guesses.")
        print_grid(grid)
        return True

    # Find a candidate '.' to guess
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == ".":  # candidate
                # Save current state
                saved = copy.deepcopy(grid)

                print(f"\n🧠 Guessing light at ({r},{c})\n")
                place_L(r, c, grid)

                # Re-run deterministic rules
                solve_grid(grid)

                # Check for contradiction
                if is_illegal_state(grid):
                    print(f"❌ Guess at ({r},{c}) led to contradiction, reverting...")
                    grid[:] = copy.deepcopy(saved)
                    grid[r][c] = "x"  # mark as not light
                    solve_grid(grid)
                    return solve_with_guess(grid)

                # Continue guessing deeper
                if solve_with_guess(grid):
                    return True

                # If deeper recursion failed → backtrack
                print(f"↩️ Backtracking from ({r},{c})")
                grid[:] = copy.deepcopy(saved)
                grid[r][c] = "x"
                solve_grid(grid)
                return solve_with_guess(grid)

    return False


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


cardinal_dir=[[0,-1],[1,0],[0,1],[-1,0]]
diagonal_dir = [[-1,-1],[-1,1],[1,-1],[1,1]]
diag_to_cardinals = {
    (-1,-1): [(0,-1), (-1,0)],  # top-left touches left and top
    (-1,1): [(0,1), (-1,0)],    # top-right touches right and top
    (1,-1): [(0,-1), (1,0)],    # bottom-left touches left and bottom
    (1,1): [(0,1), (1,0)],      # bottom-right touches right and bottom
}

place_limit = ["0","1","2","3","4","w","+"]

#url: https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/lightup.html#7x7:h1c0dBe1a3e1d4cBh

url = input("Light up url: ")

n, grid = parse_sgtatham_url(url)

print_grid(grid)
solve_with_guess(grid)
print("✅ Final solved grid:")
print_grid(grid)
