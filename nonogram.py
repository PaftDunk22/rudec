from urllib.parse import unquote

def create_grid(n):
    return [[0 for _ in range(n)] for _ in range(n)]

def print_grid_num(grid):
    for row in grid:
        print(row)
    print()

def print_grid(grid):
    for row in grid:
        print(' '.join('#' if cell == 1 else '-' if cell == -1 else '.' for cell in row))
    print()

def parse_sgtatham_url(url_string):
    
    url_string = unquote(url_string)

    if "#" in url_string:
        url_string = url_string.split("#", 1)[1]

    size_part, data_part = url_string.split(":", 1)
    n = int(size_part.split("x")[0])

    segments = data_part.split("/")

    col_segments = segments[:n]

    row_segments = segments[n:n*2]

    def parse_rule(seg):
        if seg == "":
            return []
        return [int(x) for x in seg.split(".")]

    col_rules = [parse_rule(seg) for seg in col_segments]
    row_rules = [parse_rule(seg) for seg in row_segments]

    return n, row_rules, col_rules


def generate_patterns(n, rule):
    results = [[]]
    for b_i, block_len in enumerate(rule):
        new_results = []
        for pattern in results:
            remaining = rule[b_i+1:]
            min_start = len(pattern)
            max_start = n - (sum(remaining)+len(remaining) + (block_len-1))
            for start in range(min_start, max_start):
                new = pattern + [0]*(start - len(pattern)) + [1]*block_len
                if b_i != len(rule) - 1:
                    new.append(0)
                new_results.append(new)
        
        results = new_results
    # Pad any remaining space at the end
    return [p + [0]*(n - len(p)) for p in results]

def guaranteed_overlap(patterns,n):
    if not patterns:
        return []
    overlap = []
    for i in range(n):
        col = [p[i] for p in patterns]
        if all(v == 1 for v in col):
            overlap.append(1)
        elif all(v == 0 for v in col):
            overlap.append(-1)
        else:
            overlap.append(0)
    return overlap

def filter_patterns(patterns, current_line):
    valid_patterns = []
    for p in patterns:
        clash = False
        for i, val in enumerate(p):
            if (current_line[i] == 1 and val != 1) or (current_line[i] == -1 and val != 0):
                clash = True
                break
        if not clash:
            valid_patterns.append(p)
    return valid_patterns

def apply_guaranteed_overlaps(grid, rules, axis='row'):
    n = len(grid)
    changed = False
    for i, rule in enumerate(rules):
        if axis == 'row':
            current_line = grid[i]
        else:
            current_line = [grid[j][i] for j in range(n)]

        if all(line_val == 0 for line_val in current_line) and (sum(rule) <= len(current_line) // 2):
            print("skiped",rule)
            continue

        patterns = generate_patterns(n, rule)

        if not all(val == 0 for val in current_line):
            patterns = filter_patterns(patterns, current_line)

        overlap = guaranteed_overlap(patterns,n)

        for j, val in enumerate(overlap):
            if val != 0:
                if axis == 'row':
                    if grid[i][j] != val:
                        grid[i][j] = val
                        changed = True
                else:
                    if grid[j][i] != val:
                        grid[j][i] = val
                        changed = True
    return changed

#url: https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/pattern.html#10x10:4.4/4.1/1/1/1.1/5/3.1/3.1.1.1/7.2/7.2/2.3/2.3/2.5/3.3.2/5/3.2/1.5/1/2.3/1.2


url = input("nonogram url: ")

n, row_rules, col_rules = parse_sgtatham_url(url)

grid = create_grid(n)

print("\nSize =", n , "x", n)
print("\nRow rules:")
for r in row_rules:
    print(r, end=" ")

print("\nColumn rules:")
for c in col_rules:
    print(c, end=" ")
print("\n----------------------------------------------------------")

iteration = 0
changed = True

while changed:
    iteration += 1
    changed = False
    if apply_guaranteed_overlaps(grid, row_rules, axis='row'):
        changed = True
        print("after",iteration,"row check")
        print_grid(grid)
    if apply_guaranteed_overlaps(grid, col_rules, axis='col'):
        changed = True
    print(iteration,". Pass\n")
    print_grid(grid)
