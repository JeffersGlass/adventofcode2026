from abc import abstractmethod
from typing import Protocol
import re
from itertools import combinations_with_replacement, product

class Button(Protocol):
    @abstractmethod
    def press(self, register: str) -> str:
        # Takes the current status of the microwave register as a string
        # Returns the new value of the register as a string
        ...

class AppendButton(Button):
    def __init__(self, val: str):
        self.val: str = val

    def __repr__(self) -> str:
        return f"[{self.val}]"

    def press(self, register: str) -> str:
        if register == "0": return self.val
        return register + self.val

class MultiplyButton(Button):
    def __init__(self, val: str):
        self.val: str = val

    def __repr__(self) -> str:
        return f"[*{self.val}]"

    def press(self, register: str) -> str:
        return str(int(register) * int(self.val))

class DivideButton(Button):
    def __init__(self, val: str):
        self.val: str = val

    def __repr__(self) -> str:
        return f"[/{self.val}]"

    def press(self, register: str) -> str:
        return str(int(int(register) / int(self.val)))

class ReplaceButton(Button):
    def __init__(self, _from: str, _to: str):
        self._from = _from
        self._to = _to

    def __repr__(self) -> str:
        return f"[{self._from}->{self._to}]"

    def press(self, register: str) -> str:
        return register.replace(self._from, self._to)

class OctButton(Button):
    def press(self, register: str) -> str:
        return oct(int(register))[2:]

    def __repr__(self) -> str:
        return f"[oct]"

class BkspButton(Button):
    def press(self, register: str) -> str:
        if len(register) == 1: return "0"
        return register[:-1]

    def __repr__(self) -> str:
        return f"[bksp]"

    


class Microwave:
    def __init__(self, btns: list[str]):
        self.register = "0"
        self.buttons: list[Button] = []
        for btn in btns:
            self.buttons.append(self.parse_btn(btn))

    @staticmethod
    def parse_btn(btn: str) -> Button:
        if 'bksp' in btn:
            return BkspButton()
        if 'oct' in btn:
            return OctButton()
        match btn:
            case _ if m:= re.match(r"(?P<from>\d+)->(?P<to>\d+)", btn):
                return  ReplaceButton(m.group("from"), m.group("to"))
            case _ if m:= re.match(r"\/\d+", btn):
                return DivideButton(btn.strip("/"))
            case _ if m:= re.match(r"\*\d+", btn):
                return MultiplyButton(btn.strip("*"))
            case _ if m:= re.match(r"\d+", btn):
                return AppendButton(btn)

        raise ValueError(f"'{btn}' is not a valid button designator")

def part1():
    with open("day5_data.txt", "r") as f:
        btns = [btn.strip("[]") for btn in f.readline().strip().split(" ")]

    m = Microwave(btns)
    results: set[int] = set()

    for num in range(1, 3+1):
        for combo in product(m.buttons, repeat=num):
            m.register = "0"
            for member in range(0, num):
                m.register = combo[member].press(m.register)

            results.add(int(m.register))

    print(f"Part 1 {sum(results)=}")
    

def part2():
    with open("day5_data.txt", "r") as f:
        btns = [btn.strip("[]") for btn in f.readline().strip().split(" ")]
        
    m = Microwave(btns)
    results: set[str] = {"0"}

    while True:
        print(f"\n{len(results)=}")
        #breakpoint()
        next_results: set[str] = set()
        for res in results:
            for button in m.buttons:
                if (new := button.press(res)) not in results and len(new) <= 4:
                    #print(f"Found a new number! {m.register} {button} => {res}")
                    next_results.add(new)
                else:
                    ...#print(f"Duplicate           {m.register} {button} => {res}")
        if next_results:
            results.update(next_results)
        else:
            break

    print(f"Part 2 {sum(int(r) for r in results)=}")


if __name__ == "__main__":
    part1()
    part2()