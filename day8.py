from itertools import count
from colorama import Fore,Back

styles = {
    'a': Back.RED,
    'b': Back.BLUE,
    'c': Back.GREEN,
    'd': Back.YELLOW,
    'e': Back.MAGENTA
}

def part1():
    with open("day8_data.txt", "r") as f:
        seed = f.readline().partition(":")[2].strip()
        start = int(f.readline().partition(":")[2].strip())
        length = int(f.readline().partition(":")[2].strip())

    stepper = count(1)
    while len(seed) < start + length:
        step = next(stepper)
        seed = seed + seed[step-1:step+step-1][::-1]

        # Stylized printingforanalysis
        print(f"{step:< 3} ", end = "")
        for letter in seed:
            if letter in styles:
                print(styles[letter], end = "")
            print(letter, end = "")
            if letter in styles:
                print(Back.RESET, end="")
        print("")

    print(seed[start-1:start+length-1])


def part2():


    with open("day8_data.txt", "r") as f:
        seed = f.readline().partition(":")[2].strip()
        initial_seed = seed
        start = int(f.readline().partition(":")[2].strip())
        start += 100000000000000
        length = int(f.readline().partition(":")[2].strip())

    def calc_triangular_index(seed, position):
        # get the index of the smallest triangular number greater than position + seed length
        n = 1
        while (n * (n-1)/ 2) < position + len(seed):
            n = n + 1
        return n

    print(calc_triangular_index(seed, start-1))


if __name__ == "__main__":
    part1()
    part2()