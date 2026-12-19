def part1(x):
    total = -1
    idx = 0

    pattern = list(enumerate("roygbv"))

    with open(x, "r") as f:
        text = f.read().replace("\n", "")

    it = iter(text)

    while (ch := next(it, None)) is not None:
        print(ch)
        print(pattern)
        if ch in pattern:
            print(ch)
            print(ch, pattern[ch])

    return total
