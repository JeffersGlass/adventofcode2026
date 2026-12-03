def is_aligned_square_are(lines: list[list[str]], row: int, col: int, length: int) -> bool:
    assert length >= 1
    return \
        lines[row][col] and \
        lines[row+length][col] and \
        lines[row][col+length] and \
        lines[row+length][col+length]

def part1():
    with open("day3_data.txt", "r") as f:
        lines = [[(1 if char == "#" else 0) for char in line.strip()] for line in f.readlines()]

    count = 0

    for row in range(len(lines)-1):
        for col in range(len(lines[0])-1):
            max_square_size = len(lines) - max(row, col) - 1
            for length in range(max_square_size, 0, -1):
                if is_aligned_square_are(lines, row, col, length):
                    count += 1

    print(f"Part 1 {count=}")
                    

if __name__ == "__main__":
    part1()