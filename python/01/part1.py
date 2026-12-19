from collections import Counter

def part1(x):
    with open(x, "r") as f:
        counts = Counter(f.read().splitlines()).most_common(3)
        return (int(counts[0][0]) * int(counts[1][0]) * int(counts[2][0]))
