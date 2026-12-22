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
    def add_dependency(required_by, char):
        if required_by not in dependencies:
            dependencies[required_by] = []
        dependencies[required_by].append(char)
        if char not in reverse_dependencies:
            reverse_dependencies[char] = []
        reverse_dependencies[char].append(required_by)
    def record_needs(char, instr, required_by: str):
        if char not in needs:
            needs[char] = []
        needs[char].append(instr)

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
            add_dependency(parsed[0], parsed[5])
            x = parsed[2] if parsed[1] == "+" else -int(parsed[2])
            y = parsed[4] if parsed[3] == "+" else -int(parsed[4])
            if parsed[5] in index and parsed[0] not in index:
                index[parsed[0]] = index[parsed[5]] + Point(x, y)
                fulfilled_need(parsed[0])
            elif parsed[0] in index and parsed[5] not in index:
                index[parsed[5]] = index[parsed[0]] - Point(x, y)
                fulfilled_need(parsed[5])
            elif parsed[5] in index and parsed[0] in index:
                # noop
                ...
            else:
                record_needs(parsed[5], instr, parsed[0])
                record_needs(parsed[0], instr, parsed[5])
        elif type == 2:
            # 0 = 1 -> halfway to -> 2
            # 2 = 0 + (0 - 1)
            # 1 = 0 + (0 - 2)
            add_dependency(parsed[0], parsed[1])
            add_dependency(parsed[0], parsed[2])
            if parsed[1] in index:
                if parsed[2] in index:
                    index[parsed[0]] = index[parsed[1]].halfway_to(index[parsed[2]])
                    fulfilled_need(parsed[0])
                elif parsed[0] in index:
                    index[parsed[2]] = index[parsed[0]] + (index[parsed[0]] - index[parsed[1]])
                    fulfilled_need(parsed[2])
                else:
                    record_needs(parsed[2], instr, parsed[0])
            else:
                if parsed[0] in index:
                    if parsed[2] in index:
                        index[parsed[1]] = index[parsed[0]] + (index[parsed[0]] - index[parsed[2]])
                        fulfilled_need(parsed[1])
                    else:
                        record_needs(parsed[2], instr, parsed[1])
                else:
                    # none exist yet
                    record_needs(parsed[1], instr, parsed[0])
    for i in instructions:
        instr = parse_instruction(i)
        apply_instruction(instr)

    # build chain
    def print_chain(start: str):
        print("### " + start)
        step = set([(start, start in index)])
        print(step)
        print("chain dependents")
        while len(step) > 0:
            step = set([(ni, ni in index) for n in step if n[0] in dependencies for ni in dependencies[n[0]]])
            print(step)
        step = set([(start, start in index)])
        print("chain reverse")
        while len(step) > 0:
            step = set([(ni, ni in index) for n in step if n[0] in reverse_dependencies for ni in reverse_dependencies[n[0]]])
            print(step)
    print_chain("X")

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

    return index["X"]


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

    instructions = """
    A is at 10,20
    A is +2,-4 from B
    M is at 6,30
    M is between B and D
    P is between D and Q
    P is between E and Q
    U is between E and V
    U is between W and Y
    Z is between Y and K
    Z is between V and K
    W is +3,+3 from X
    """
    instructions = split_instructions(instructions)
    index = apply_intructions(instructions)
    test_case(index["B"], (8, 24))
    test_case(index["D"], (4, 36))
    test_case(index["E"], (4, 36))


if __name__ == "__main__":
    tests()
    print("First", first())
    #print("Second", second())
