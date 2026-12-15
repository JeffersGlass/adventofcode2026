from turtle import back
from typing import Callable
import re

def part1():
    coords_rules = {}

    def parse_line(line: str) -> tuple[str, Callable]:
        match line:
            case _ if m:= re.match(r"(?P<name>[A-Z]+) is at (?P<coords>\d+,\d+)", line):
                def inner_a():
                    print(f"Evaluating {m.group("name")}")
                    return tuple(int(d) for d in m.group("coords").split(","))
                return m.group("name"), inner_a
            case _ if m:= re.match(r"(?P<name>[A-Z]+) is (?P<delta>[+-]?\d+,[+-]\d+) from (?P<other>[A-Z]+)", line):
                def inner_b():
                    print(f"Evaluating {m.group("name")}")
                    other = coords_rules[m.group("other")]()
                    delta = tuple(int(d) for d in m.group("delta").split(","))
                    return (other[0] + delta[0], other[1] + delta[1])
                return m.group("name"), inner_b
            case _ if m:= re.match(r"(?P<name>[A-Z]+) is between (?P<other_a>[A-Z]+) and (?P<other_b>[A-Z]+)", line):
                def inner_c():
                    print(f"Evaluating {m.group("name")}")
                    other_a = coords_rules[m.group("other_a")]()
                    other_b = coords_rules[m.group("other_b")]()
                    return (
                        int((other_a[0] + other_b[0])/2),
                        int((other_a[1] + other_b[1])/2)
                    )
                return m.group("name"), inner_c
            case _:
                raise ValueError(f"Line {line} did not match any rules")

    with open("day7_data.txt", "r") as f:
        lines = f.readlines()

    for line in lines:
        name, rule = parse_line(line)
        coords_rules[name] = rule

    result = coords_rules['SHOVEL']()
    print(f"SHOVEL: {','.join(str(r) for r in result)}")


def part2():
    #TODO attempted to supplement the strategy from part 1 by adding reversed rules for the delta relationships
    #But that didn't get us anywhere and lead to recursion
    coords_rules = {}
    backup_rules = {}

    def parse_line(line: str) -> list[tuple[str, Callable]]:
        #TODO need ot update these to return lists of rules
        match line:
            case _ if m:= re.match(r"(?P<name>[A-Z]+) is at (?P<coords>\d+,\d+)", line):
                def inner_a():
                    print(f"Evaluating {m.group("name")}")
                    return tuple(int(d) for d in m.group("coords").split(","))
                return [(m.group("name"), inner_a)]
            case _ if m:= re.match(r"(?P<name>[A-Z]+) is (?P<delta>[+-]?\d+,[+-]\d+) from (?P<other>[A-Z]+)", line):
                delta = tuple(int(d) for d in m.group("delta").split(","))
                assert len(delta) == 2
                reversed_delta = (-delta[0], -delta[1])
                def build_rule(name: str, other_name: str, this_delta: tuple[int,int]):
                    def inner_b():
                        print(f"Evaluating {name}")
                        other = coords_rules[other_name]()
                        return (other[0] + this_delta[0], other[1] + this_delta[1])
                    return inner_b
                return [
                    (m.group("name"), build_rule(m.group("name"), m.group("other"), delta)),
                    (m.group("other"), build_rule(m.group("other"), m.group("name"), reversed_delta))
                    ]
            case _ if m:= re.match(r"(?P<name>[A-Z]+) is between (?P<other_a>[A-Z]+) and (?P<other_b>[A-Z]+)", line):
                def inner_c():
                    print(f"Evaluating {m.group("name")}")
                    other_a = coords_rules[m.group("other_a")]()
                    other_b = coords_rules[m.group("other_b")]()
                    return (
                        int((other_a[0] + other_b[0])/2),
                        int((other_a[1] + other_b[1])/2)
                    )
                return [(m.group("name"), inner_c)]
            case _:
                raise ValueError(f"Line {line} did not match any rules")

    with open("day7_data.txt", "r") as f:
        lines = f.readlines()

    for line in lines:
        parsage = parse_line(line)
        name, rule = parsage[0]
        coords_rules[name] = rule
        if len(parsage) > 1:
            name, rule = parsage[1]
            backup_rules[name] = rule

    for name in backup_rules:
        if name not in coords_rules:
            coords_rules[name] = backup_rules[name]

    result = coords_rules['X']()
    print(f"X: {','.join(str(r) for r in result)}")

if __name__ == "__main__":
    part1()
    part2()