from itertools import count
import re
from typing import Iterable, Sequence

def part1():
    lights: dict[int, tuple[int, ...]] = {}
    with open("day6_data.txt", "r") as f:
        for line in f.readlines():
            m = re.match(r"(?P<name>\d+)-(?P<connections>[\d,]+)", line)
            if not m: raise ValueError(f"Could not parse line: {line}")
            lights[int(m.group("name"))] = tuple(int(s) for s in m.group("connections").split(','))

    # Any lights that are only mentioned as neighbors of other lights need a blank tuple
    # in the dict to start with
    blanks_to_add = []
    for id in lights:
        for member in lights[id]:
            if member not in lights:
                blanks_to_add.append(member)

    for id in blanks_to_add:
        lights[id] = tuple()

    # Make sure all neighbors of all lights are listed under both lights
    for id in lights:
        for member in lights[id]:
            existing_members = set(lights[member])
            existing_members.add(id)
            lights[member] = tuple(existing_members)

    # Track the cardinality of each point (distance from the edge)
    cardinality: dict[int, int] = {}

    # Corners have 2 neighbors, edges have 3. Easy place to start
    corners = [id for id in lights if len(lights[id]) == 2]
    edges = [id for id in lights if len(lights[id]) == 3]

    for id in lights:
        if id in corners: cardinality[id] = -1; continue
        if id in edges: cardinality[id] = 0; continue

    # Work our way in from the outside in successive rings
    for card in count(1):
        any_updates = False
        for id in lights:
            if id in cardinality: continue
            if any((neighbor in cardinality and cardinality[neighbor] == card - 1) for neighbor in lights[id]):
                cardinality[id] = card
                any_updates = True
        if not any_updates: break

    print(f"Part 1 - Center: {max(cardinality, key=lambda k: cardinality[k])}")


def part2():     
    lights: dict[int, tuple[int, ...]] = {}
    with open("day6_data.txt", "r") as f:
        for line in f.readlines():
            m = re.match(r"(?P<name>\d+)-(?P<connections>[\d,]+)", line)
            if not m: raise ValueError(f"Could not parse line: {line}")
            lights[int(m.group("name"))] = tuple(int(s) for s in m.group("connections").split(','))

    # Any lights that are only mentioned as neighbors of other lights need a blank tuple
    # in the dict to start with
    blanks_to_add = []
    for id in lights:
        for member in lights[id]:
            if member not in lights:
                blanks_to_add.append(member)

    for id in blanks_to_add:
        lights[id] = tuple()

    # Make sure all neighbors of all lights are listed under both lights
    for id in lights:
        for member in lights[id]:
            existing_members = set(lights[member])
            existing_members.add(id)
            lights[member] = tuple(existing_members)

    #TODO
    ## Pick an arbitrary corner as top left
    ## Flood from there to build grid structure
    ## Flood fill from ID 1 to ID 2 to find grid size and direction
    ## Check where ID 3 is to confirm orientation
    ## Calc position of ID 2026
    

if __name__ == "__main__":
    part1()
    part2()