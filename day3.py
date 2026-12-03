def is_aligned_square_at(lines: list[list[str]], row: int, col: int, length: int) -> bool:
    assert length >= 1
    return \
        lines[row][col] and \
        lines[row+length][col] and \
        lines[row][col+length] and \
        lines[row+length][col+length]

def is_rotated_square_at(lines: list[list[str]], row: int, col: int, row_delta: int, col_delta: int) -> bool:
    #print(f"Examining square starting at {row=} {col=} with delta ({row_delta},{col_delta})")
    if not lines[row][col]: return False
    coords = [
        (row, col), 
        (row+row_delta,col+col_delta),
        (row-col_delta,col+row_delta),
        (row-col_delta+row_delta,col+row_delta+col_delta),
    ]

    num_rows = len(lines)
    num_cols = len(lines[0])

    for coord in coords:
        if coord[0] < 0 or coord[0] >= num_rows: 
            #print(f"\tCorner at {coord[0]},{coord[1]} is OOB (row)")
            return False
        if coord[1] < 0 or coord[1] >= num_cols: 
            #print(f"\tCorner at {coord[0]},{coord[1]} is OOB (col)")
            return False
        #print(f"\tCorner at {coord[0]},{coord[1]} is {'#' if lines[coord[0]][coord[1]] else '.'}")

        
    result = all(lines[coord[0]][coord[1]] for coord in coords)

    if result:
        #print(f"\tYESSSS Square at {coords}")
        return set(coords)
    return False


def part1():
    with open("day3_data.txt", "r") as f:
        lines = [[(1 if char == "#" else 0) for char in line.strip()] for line in f.readlines()]

    count = 0

    for row in range(len(lines)-1):
        for col in range(len(lines[0])-1):
            max_square_size = len(lines) - max(row, col) - 1
            for length in range(max_square_size, 0, -1):
                if is_aligned_square_at(lines, row, col, length):
                    count += 1

    print(f"Part 1 {count=}")

def part2():
    with open("day3_data.txt", "r") as f:
        lines = [[(1 if char == "#" else 0) for char in line.strip()] for line in f.readlines()]

    squares: list[set[tuple[int, int]]] = list()

    for row in range(len(lines)-1):
        for col in range(len(lines[0])-1):
            if not lines[row][col]:
                #print(f"{row=},{col=} is empty")
                continue
            for row_delta in range(0, len(lines) - row + 1):
                for col_delta in range(-col, len(lines[0]) - col + 1):
                    if (row_delta, col_delta) == (0, 0): 
                        #print(f"{row},{col} Delta is 0,0, continuing")
                        continue
                    if res := is_rotated_square_at(lines, row, col, row_delta, col_delta):
                        duplicate = any(res == elem for elem in squares)
                        if not duplicate:
                            squares.append(res)

    print(f"Part 2 count={len(squares)}")


if __name__ == "__main__":
    part1()
    part2()