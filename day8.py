from itertools import count

def part1():
    with open("day8_data.txt", "r") as f:
        seed = f.readline().partition(":")[2].strip()
        start = int(f.readline().partition(":")[2].strip())
        length = int(f.readline().partition(":")[2].strip())

    stepper = count(1)
    while len(seed) < start + length:
        step = next(stepper)
        seed = seed + seed[step-1:step+step-1][::-1]

    print(seed[start-1:start+length-1])


def part2():
    with open("day8_data.txt", "r") as f:
        ...

if __name__ == "__main__":
    part1()
    part2()