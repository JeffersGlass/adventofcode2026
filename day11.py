import operator
import re


def part1():
    with open("day11_data.txt", "r") as f:
        instructions = [line.strip() for line in f.readlines()]

    def process_line(acc: int, line:str) -> int:
        match line:
            case _ if m:= re.match(r"acc = acc \+ (?P<num>[-\d]+)(?P<cond> if acc (?P<gtlt>[<>]) (?P<cond_num>[-\d]*))?", line):
                if m.group("cond"):
                    if m.group("gtlt") == "<": op = operator.lt
                    else: op = operator.gt
                    if op(acc, int(m.group("cond_num"))):
                        return acc + int(m.group("num"))
                    else:
                        return acc
                else:
                        return acc + int(m.group("num"))

            case _ if m:= re.match(r"acc = (?P<num>[-\d]+) - acc(?P<cond> if acc (?P<gtlt>[<>]) (?P<cond_num>[-\d]*))?", line):
                if m.group("cond"):
                    if m.group("gtlt") == "<": op = operator.lt
                    else: op = operator.gt
                    if op(acc, int(m.group("cond_num"))):
                        return int(m.group("num")) - acc
                    else:
                        return acc
                else:
                        return int(m.group("num")) - acc
                
            case _:
                raise ValueError(f"Invalid line: {line}")


    acc = 2026
    for line in instructions:
         acc = process_line(acc, line)
    print(f"{acc=}")

def part2():
    with open("day11_data.txt", "r") as f:
        instructions = [line.strip() for line in f.readlines()]

    def process_line_inverted(acc: list[int], line:str) -> list[int]:
        # Given a line instruction and a list of possible values for the
        # accumulator after that instruction, return the list of possible
        # accumulator values before that line 
        possible_accs = []
        for after_val in acc:
            match line:
                case _ if m:= re.match(r"acc = acc \+ (?P<num>[-\d]+)(?P<cond> if acc (?P<gtlt>[<>]) (?P<cond_num>[-\d]*))?", line):
                    if m.group("cond"):
                        if m.group("gtlt") == "<": op = operator.lt
                        else: op = operator.gt
                        target = after_val - int(m.group("num"))
                        if op(target, int(m.group("cond_num"))):
                            possible_accs.extend([target, after_val])
                        else:
                            possible_accs.append(target)
                    else:
                        possible_accs.append(after_val - int(m.group("num")))
                case _ if m:= re.match(r"acc = (?P<num>[-\d]+) - acc(?P<cond> if acc (?P<gtlt>[<>]) (?P<cond_num>[-\d]*))?", line):
                    if m.group("cond"):
                        if m.group("gtlt") == "<": op = operator.lt
                        else: op = operator.gt
                        target = -after_val + int(m.group("num"))
                        if op(target, int(m.group("cond_num"))):
                            possible_accs.extend([target, after_val])
                        else:
                            possible_accs.append(target)
                    else:
                        possible_accs.append(-after_val + int(m.group("num")))
                case _:
                    raise ValueError(f"Invalid line: {line}")
        return possible_accs
    
    acc = [2026]
    for line in instructions[::-1]:
        print(f"After: {acc=}")      
        print(line)  
        acc = list(set(process_line_inverted(acc, line)))
        print(f"Before: {acc=}")
        print()
        breakpoint()
    print(f"{acc=}")
    print(f"{len(acc)=}")

if __name__ == "__main__":
    part1()
    part2()