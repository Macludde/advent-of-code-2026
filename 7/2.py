from random import gauss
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

type Part = tuple[str, str, float] | tuple[str, str] # [token, is_y, amount]

def apply_intructions(instructions):
    parsed_instructions = []
    tokens = {}
    def add_token(token):
        if token in tokens:
            return
        tokens[token] = len(tokens)
    for i in instructions:
        instr = parse_instruction(i)
        parsed_instructions.append(instr)
        type, parsed = instr
        if type == 0:
            add_token(parsed[0])
        elif type == 1:
            add_token(parsed[0])
            add_token(parsed[5])
        else:
            add_token(parsed[0])
            add_token(parsed[1])
            add_token(parsed[2])


    equations: list[list[float]] = []
    index: dict[str, Point] = {}
    def empty_equation()->list[float]:
        return [0] * (len(tokens) * 2 + 1) # 2 values per token (x and y) + answer

    def add_equation(parts: list[Part], result: float):
        equation = empty_equation()
        for part in parts:
            token = part[0]
            dim = part[1]
            equation[tokens[token]*2+(1 if dim == 'y' else 0)] = part[2] if len(part) == 3 else 1
        equation[-1] = result
        equations.append(equation)


    for type, parsed in parsed_instructions:
        if type == 0:
            # A = (x,y)
            A, x, y = parsed
            add_equation([(A, 'x')], float(x))
            add_equation([(A, 'y')], float(y))
        elif type == 1:
            # A = (x,y) + B
            # A - B = (x,y)
            A, x_sign, x, y_sign, y, B = parsed
            x = float(x) if x_sign == "+" else -float(x)
            y = float(y) if y_sign == "+" else -float(y)
            add_equation([(A, 'x'), (B, 'x', -1)], x)
            add_equation([(A, 'y'), (B, 'y', -1)], y)
        else:
            # A = (B + C) / 2
            # 2A = B + C => 2A - B - C = 0
            A, B, C = parsed
            add_equation([(A, 'x', 2), (B, 'x', -1), (C, 'x', -1)], 0)
            add_equation([(A, 'y', 2), (B, 'y', -1), (C, 'y', -1)], 0)
    print(len(tokens))
    print(len(equations))
    print(gauss)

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
    test_case(index["W"], (4, 36))
    test_case(index["X"], (1, 33))


if __name__ == "__main__":
    tests()
    print("First", first())
    #print("Second", second())
