def part1(x):
    total = 0
    pattern = "roygbv"
    lookup = {ch: idx for idx, ch in enumerate(pattern)}

    with open(x, "r") as f:
        line = f.read().strip()

    idx = 0
    for c in line:
        if c in lookup:
            dist = (lookup[c] - idx) % len(pattern) or len(pattern)
            total += dist
            idx = lookup[c]
    return total
