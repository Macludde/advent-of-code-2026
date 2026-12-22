import re

def read_file(name):
    try:
        with open(f"data/{name}.txt", "r") as file:
            data = file.read()
        return data
    except FileNotFoundError:
        print(f"Error: file data/{name}.txt does not exist.")
        return ""

class Point:
    x: int
    y: int

    def __init__(self, x, y):
        self.x, self.y = int(x), int(y)

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return Point(self.x * other, self.y * other)

    def __truediv__(self, other):
        if isinstance(other, Point):
            return Point(self.x / other.x, self.y / other.y)
        return Point(self.x / other, self.y / other)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def halfway_to(self, other):
        vector = other - self
        half = vector / 2
        return self + half

set_regex = r'([A-Z]+) is at (\d+),(\d+)'
relative_regex = r'([A-Z]+) is (\+|-)(\d+),(\+|-)(\d+) from ([A-Z]+)'
between_regex = r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)'
type Instruction =  tuple[int, list[str]]
def parse_instruction(instruction)->Instruction:
    match = re.search(set_regex, instruction)
    if match:
        return 0, list(match.groups())
    match = re.search(relative_regex, instruction)
    if match:
        return 1, list(match.groups())
    match = re.search(between_regex, instruction)
    if match:
        return 2, list(match.groups())
    raise Exception()

def split_instructions(text):
    return [i.strip() for i in text.split("\n") if len(i.strip()) > 0]

def apply_intructions(instructions):
    index: dict[str, Point] = {}
    needs: dict[str, list[Instruction]] = {} # char is needed for the instructions in its place. needs[char] finds instructions that depends on it.
    dependencies: dict[str, list[str]] = {} # dict[A,[B,C]]. A is halfway between B and C. A requires B and C. dependencies[char] finds what needs to be solved first
    reverse_dependencies: dict[str, list[str]] = {}
    def record_needs(char, instr, required_by: str):
        if char not in needs:
            needs[char] = []
        needs[char].append(instr)
        if required_by not in dependencies:
            dependencies[required_by] = []
        dependencies[required_by].append(char)
        if char not in reverse_dependencies:
            reverse_dependencies[char] = []
        reverse_dependencies[char].append(required_by)

    def fulfilled_need(char):
        if char not in needs or len(needs[char]) == 0:
            return
        instructions = needs[char]
        needs[char] = []
        for i in instructions:
            apply_instruction(i)

    def apply_instruction(instr: Instruction):
        type, parsed = instr
        if type == 0:
            index[parsed[0]] = Point(parsed[1], parsed[2])
            fulfilled_need(parsed[0])
        elif type == 1:
            if parsed[5] in index:
                x = parsed[2] if parsed[1] == "+" else -int(parsed[2])
                y = parsed[4] if parsed[3] == "+" else -int(parsed[4])
                index[parsed[0]] = index[parsed[5]] + Point(x, y)
                fulfilled_need(parsed[0])
            else:
                record_needs(parsed[5], instr, parsed[0])
        elif type == 2:
            if parsed[1] in index:
                if parsed[2] in index:
                    index[parsed[0]] = index[parsed[1]].halfway_to(index[parsed[2]])
                    fulfilled_need(parsed[0])
                else:
                    record_needs(parsed[2], instr, parsed[0])
            else:
                record_needs(parsed[1], instr, parsed[0])
    for i in instructions:
        instr = parse_instruction(i)
        apply_instruction(instr)

    left = [n for n in needs if len(n) > 0 and n not in index]
    # build chain
    next: set[str] = set(["x"])
    chain = []
    while len(next) > 0:
        chain.append(list(next))
        next = set([ni for n in next if n in dependencies for ni in dependencies[n]])
    print("chain dependents", chain)
    chain = []
    while len(next) > 0:
        chain.append(list(next))
        next = set([ni for n in next if n in reverse_dependencies for ni in reverse_dependencies[n]])
    print("chain dependents", chain)

    print(left)
    return index

def first():
    data = read_file("first")
    instructions = split_instructions(data)
    index = apply_intructions(instructions)

    return index["SHOVEL"]


def second():
    data = read_file("first")
    instructions = split_instructions(data)
    index = apply_intructions(instructions)

    return index["KBH"]


def test_case(actual, expected, name=None):
    if str(actual) != str(expected):
        print(f"### TEST FAILED {name if name is not None else ""} ###\n  ACTUAL: {actual}\nEXPECTED: {expected}")


def tests():
    test_case(Point(1,2) + Point(3,4), Point(4, 6))
    test_case(Point(1,2) - Point(3,4), Point(-2,-2))
    test_case(Point(1,2) * 4, Point(4,8))
    test_case(Point(3, 6) / 3, Point(1,2))
    test_case(Point(3, 6) == Point(3,6), True)
    test_case(Point(3, 6) == Point(4,6), False)
    test_case(Point(100, 100).halfway_to(Point(150,300)), Point(125, 200))

    instructions = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
    instructions = split_instructions(instructions)
    index = apply_intructions(instructions)
    test_case(index["A"], Point(10606,13707), "A")
    test_case(index["B"], Point(10623,13546), "B")
    test_case(index["C"], Point(10410,13777), "C")
    test_case(index["D"], Point(10501,13717), "D")
    test_case(index["E"], Point(10379,13888), "E")
    test_case(index["F"], Point(9960,13817), "F")
    test_case(index["SHOVEL"], Point(10185,13797), "SHOVEL")


if __name__ == "__main__":
    tests()
    print("First", first())
    print("Second", second())
