from collections import deque
from itertools import cycle
from heapq import heappush, heappop

def literal_inst_suffices_for_barcode(inst: str, barcode: str):
    inst_cycle = cycle(inst)
    for i, char in enumerate(barcode):
        inst_value = next(inst_cycle)
        if char == "?" or inst_value == "?": 
            continue
        if not char == inst_value:
            return False
    return True

def generate_instrs_from_smudged(inst: str) -> list[str]:
    to_process = [inst]
    res = []
    while to_process:
        current = to_process.pop()
        if not "?" in current:
            res.append(current)
            continue

        for replacement in "roygvb":
            before, q, after = current.partition("?")
            to_process.append(before + replacement + after)

    assert not any("?" in pos for pos in res)
    return res

    

def part1():
    with open("day4_data.txt", "r") as f:
        barcodes = [line.strip() for line in f.readlines()]

    total_instructions = 0

    for barcode in barcodes:
        inst = ""
        barcode_done = False

        for char in barcode:
            inst += char
            for option in generate_instrs_from_smudged(inst):
                if literal_inst_suffices_for_barcode(option, barcode):
                    total_instructions += len(option)
                    barcode_done = True
                    break
            if barcode_done: break
        else:
            raise RuntimeError("No valid pattern found")

    print(f"{total_instructions=}")

def part2():
    with open("day4_data.txt", "r") as f:
        barcode = "".join(line.strip() for line in f.readlines())

    inst = ""
    done = False

    for char in barcode:
        inst += char
        possible_masks = []
        heappush(possible_masks, (inst.count("?"), inst))

        while possible_masks:
            option: str = heappop(possible_masks)[1]
            if literal_inst_suffices_for_barcode(option, barcode):
                # Once we're here, we know we have an inst like "rro??v?bsr" that potentially matches
                # all the literals, but may not have a valid wildcard match on the ??. Now we need to find
                # if there's any possible options for wildcards that do work

                if "?" in option:
                    for replacement in "roygvb":
                        # Replace the first '?' with each of the possible replacement options,
                        # and add them to the heap. We want to prioritize looking at options that 
                        # fewest '?' left in them, since they're the furthest along
                        before, _, after = option.partition("?")
                        new_inst = before + replacement + after
                        heappush(possible_masks, (inst.count("?"), new_inst))
                else:
                    # Once we find an option that does work and has no '?', we're done!
                    print(f"DONE {len(option)=}")
                    done = True
                    break
        
        if done: break


if __name__ == "__main__":
    part1()
    part2()