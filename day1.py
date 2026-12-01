from collections import Counter
from math import prod
from operator import getitem, itemgetter


def part1():
    with open("day1_data.txt", "r") as f:
        data = [int(s.strip()) for s in f.readlines()]

    values = Counter(data)
    print(f"Part 1: {prod(getitem(x, 0) for x in values.most_common(3))}")

def part2():
    with open("day1_data.txt", "r") as f:
        data = [int(s.strip()) for s in f.readlines()]

    values = Counter(data)

    s = sorted(values.items(), key=itemgetter(1), reverse=False)
    print(s[:3])
    print(f"Part 2: {prod(getitem(x, 0) for x in s[:3])}")

if __name__ == "__main__":
    part1()
    part2()
