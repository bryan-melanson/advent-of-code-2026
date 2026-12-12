from collections import Counter

def part2(x):
    with open(x, "r") as f:
        counts = Counter(f.read().splitlines()).most_common()[:-3-1:-1]
        print(counts)
        return (int(counts[0][0]) * int(counts[1][0]) * int(counts[2][0]))
