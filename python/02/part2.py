from collections import Counter

def part2(x):
    total = 0
    pattern = "roygbv"
    pattern_len = len(pattern)
    lookup = {ch: i for i, ch in enumerate(pattern)}

    with open(x, "r") as f:
        line = f.read().strip()

    counts = Counter(line)

    pos = 0
    while counts:
        for k in range(pattern_len):
            c = pattern[(pos - k) % pattern_len]
            if c in counts:
                break

        total += (lookup[c] - pos) % pattern_len or pattern_len
        pos = lookup[c]

        counts[c] -= 1
        if counts[c] == 0:
            del counts[c]

    return total
