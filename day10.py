from itertools import combinations
from math import prod


type GridType = dict[int, dict[int, str]]
type DistanceField = dict[tuple[int, int], int]

def print_map(map: GridType, distances: DistanceField | None = None):
    for l in sorted(map.keys()):
        for c in sorted(map[l].keys()):
            if distances and (l, c) in distances: print(str(distances[(l,c)])[-1], end = "")
            else: print(map[l][c], end = "")
        print("")

def part1():     
    with open("day10_data.txt", "r") as f:
        regions_data = f.read().split("\n\n")
        regions: list[GridType] = []
        for region in regions_data:
            reg: GridType = {}
            for l, line in enumerate(region.split("\n")):
                line_data: dict[int, str]= {}
                for c, char in enumerate(line):
                    line_data[c] = char
                reg[l] = line_data
            regions.append(reg)

    def get_locations_of(char: str, map: GridType) -> list[tuple[int, int]]:
        locs = []
        for l in map:
            for c in map[l]:
                if map[l][c] == char:
                    locs.append((l,c))
        return locs

    def is_blocked(line: int, char: int, grid: GridType) -> bool:
        if line < 0 or line > len(grid) - 1 or char < 0 or char > len(grid[0]) - 1:
            return True
        return grid[line][char] not in ('.', "S", "@")

    def neighbors(line: int, char: int) -> tuple[tuple[int, int], ...]:
        return (
            (line - 1, char), # up
            (line + 1, char), # down
            (line, char - 1), # left
            (line, char + 1),  # right
        )

    def pathfind_distance(_from: tuple[int, int], _to: tuple[int, int], map: GridType) -> int:
        possible_locations: DistanceField = {_from: 0}
        visited_locations: DistanceField = {}

        while possible_locations:
            # Move a new location to explore into visited
            (l, c), dist = possible_locations.popitem()
            visited_locations[(l, c)] = dist
            ...#print(f"Examining location {l,c} with distance {dist}")

            unblocked_neighbors = [(_n, dist+1) for _n in neighbors(l, c) if not is_blocked(_n[0], _n[1], map)]
            for _n in unblocked_neighbors:
                if not any(visited == _n[0] for visited in visited_locations):
                    ...#print(f"Want to examine location {_n[0]}")
                    possible_locations[_n[0]] = _n[1]
                else:
                    ...#print(f"Have already visited {_n[0]}")
            if _to in possible_locations:
                return possible_locations[_to]

            ...#print_map(map, visited_locations)
            ...#print(f"{possible_locations=}")

        return -1
            

    # for r, reg in enumerate(regions):
    #     print(f"Region {r}")
    #     robots = get_locations_of("@", reg)
    #     shelters = get_locations_of("S", reg)
    #     print(f"Robots at: {robots}")
    #     print(f"Shelters at: {shelters}")
    #     print(f"{pathfind_distance(robots[0], shelters[0], reg)=}")   
    #     print("") 

    min_steps_per_region: list[int] = []
    for region in regions:
        robots = get_locations_of("@", region)
        shelters = get_locations_of("S", region)

        min_total_length = 99999999999999999999
        for shelter_order in combinations(shelters, len(shelters)):
            order_total_distance = 0
            for robot, shelter in zip(robots, shelter_order):
                path_distance = pathfind_distance(robot, shelter, region)
                order_total_distance += path_distance
            min_total_length = min(min_total_length, order_total_distance)
        min_steps_per_region.append(min_total_length)

    print(f"Min Region Product = {prod(min_steps_per_region)}")

        

        



def part2():     
    with open("day10_data.txt", "r") as f:
        ...

if __name__ == "__main__":
    part1()
    part2()