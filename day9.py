from copy import deepcopy

type GridType = dict[int, dict[int, str]]

def part1():
    grid: GridType = {}
    with open("day9_data.txt", "r") as f:
        for y, line in enumerate(f.readlines()):
            grid[y] = {}
            for x, char in enumerate(line.strip()):
                grid[y][x] = char

    def is_blocked(line: int, char: int, grid: GridType) -> bool:
        if line < 0 or line > len(grid) - 1 or char < 0 or char > len(grid[0]) - 1:
            return True
        return grid[line][char] != '.'

    def neighbors(line: int, char: int) -> tuple[tuple[int, int], ...]:
        return (
            (line - 1, char), # up
            (line + 1, char), # down
            (line, char - 1), # left
            (line, char + 1),  # right
        )

    num_lines = len(grid)
    width_chars= len(grid[0])

    #TODO something is not right with how we're deciding to fill things in.Perhaps in the is_blocked logic?
    any_new = True
    new_grid = deepcopy(grid)
    while any_new:
        any_new = False
        for line_num in range(num_lines):
            for char_num in range(width_chars):
                if grid[line_num][char_num] != '.': continue
                if [is_blocked(neighbor[0],neighbor[1],grid) for neighbor in neighbors(line_num, char_num)].count(True) != 2: continue
                #We need to fill in a new square!
                any_new = True
                if is_blocked(line_num-1, char_num, grid) and is_blocked(line_num+1, char_num, grid): new_grid[line_num][char_num] = "-"; continue
                if is_blocked(line_num, char_num+1, grid) and is_blocked(line_num, char_num-1, grid): new_grid[line_num][char_num] = "|"; continue
                if is_blocked(line_num-1, char_num, grid) and is_blocked(line_num, char_num-1, grid): new_grid[line_num][char_num] = "F"; continue
                if is_blocked(line_num-1, char_num, grid) and is_blocked(line_num, char_num+1, grid): new_grid[line_num][char_num] = "7"; continue
                if is_blocked(line_num+1, char_num, grid) and is_blocked(line_num, char_num-1, grid): new_grid[line_num][char_num] = "L"; continue
                if is_blocked(line_num+1, char_num, grid) and is_blocked(line_num, char_num+1, grid): new_grid[line_num][char_num] = "J"; continue
        grid = deepcopy(new_grid)

        for line_num in range(num_lines):
            for char_num in range(width_chars):
                print(grid[line_num][char_num], end = "")
            print()
        print()
        
        

def part2():
    with open("day8_data.txt", "r") as f:
        ...

if __name__ == "__main__":
    part1()
    part2()