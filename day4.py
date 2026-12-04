from itertools import cycle
from operator import ge

def literal_inst_suffices_for_barcode(inst: str, barcode: str):
    inst_cycle = cycle(inst)
    for char in barcode:
        inst_value = next(inst_cycle)
        if char == "?": continue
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
    ...

if __name__ == "__main__":
    part1()
    part2()