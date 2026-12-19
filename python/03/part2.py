def part2(x):
    with open(x, "r") as f:
        grid = [line for line in f.read().splitlines() if line]

    trees = [(r, c) for r, row in enumerate(grid)
                    for c, ch in enumerate(row) if ch == '#']
    tree_set = set(trees)

    count = 0
    for i in range(len(trees)):
        r1, c1 = trees[i]
        for j in range(i + 1, len(trees)):
            r2, c2 = trees[j]
            dr, dc = r2 - r1, c2 - c1

            for pr, pc in ((-dc, dr), (dc, -dr)):
                if (r1 + pr, c1 + pc) in tree_set and (r2 + pr, c2 + pc) in tree_set:
                    count += 1

    return count // 4
