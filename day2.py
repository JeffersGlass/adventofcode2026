from collections import Counter, defaultdict

def part1():
    with open("day2_data.txt", "r") as f:
        program = f.readline().strip()

    waypoints = "roygbv"
    current_letter = "r"
    distance = 0

    for inst in program:
        current_index = waypoints.index(current_letter)
        next_index = waypoints.index(inst)
        step = next_index - current_index
        if step <= 0: step += 6
        distance += step
        current_letter = inst

    print(f"Part 1 {distance=}")

def part2():
    with open("day2_data.txt", "r") as f:
            program = f.readline().strip()

    inst_piles = defaultdict(int)
    inst_piles.update(Counter(program))

    waypoints = ("roygbv" * 2)[::-1]
    current_letter = "r"
    distance = 0

    while any(v > 0 for v in inst_piles.values()):
        if inst_piles[current_letter] > 0:
            distance += 6
            inst_piles[current_letter] -= 1
            continue
         
        for i in range(1, 6):
            next_closest_letter = waypoints[waypoints.index(current_letter) + i]
            if inst_piles[next_closest_letter] > 0:
                distance += 6-i
                inst_piles[next_closest_letter] -= 1
                current_letter = next_closest_letter
                break
        else:
            raise RuntimeError("Should always find one matching letter")

    print(f"Part 2 {distance=}")           
              

if __name__ == "__main__":
    part1()
    part2()

        