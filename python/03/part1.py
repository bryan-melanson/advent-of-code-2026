def part1(x):
    with open(x, "r") as f:
        grid = [list(line) for line in f.read().splitlines() if line]

    rows = len(grid)
    cols = len(grid[0])
    total = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != '#':
                continue
            d = 1
            while r + d < rows and c + d < cols:
                if (grid[r][c + d] == '#' and        # top-right
                    grid[r + d][c] == '#' and        # bottom-left
                    grid[r + d][c + d] == '#'):      # bottom-right
                    total += 1
                d += 1

    return total
