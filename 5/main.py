from dataclasses import dataclass
from functools import lru_cache
from math import floor, inf
import math
import re
from enum import Enum
import sys

sys.setrecursionlimit(10000)
regexes = [
    re.compile("\\[(\\d*)\\]"),
    re.compile("\\[\\*(\\d*)\\]"),
    re.compile("\\[\\/(\\d*)\\]"),
    re.compile("\\[(\\d*)->(\\d*)\\]"),
    re.compile("\\[oct\\]"),
    re.compile("\\[bksp\\]"),
]

# class syntax
class Op(Enum):
    ADD = 1
    MULT = 2
    DIV = 3
    REPLACE = 4
    OCT = 5
    BKSP = 6

@dataclass
class Operation:
    type: Op
    value1: int = 0
    value2: int = 0

    def __repr__(self) -> str:
        match self.type:
            case Op.ADD:
                return f"[{self.value1}]"
            case Op.MULT:
                return f"[*{self.value1}]"
            case Op.DIV:
                return f"[/{self.value1}]"
            case Op.REPLACE:
                return f"[{self.value1}->{self.value2}]"
            case Op.OCT:
                return "[oct]"
            case Op.BKSP:
                return "[bksp]"
        return ""

def read_file(name):
    try:
        with open(f"data/{name}.txt", "r") as file:
            data = file.read()
        return data
    except FileNotFoundError:
        print(f"Error: file data/{name}.txt does not exist.")
        return ""

def to_octal(number):
    return int(oct(number)[2:])

def perform_operation(number: int, operation: Operation):
    match operation.type:
        case Op.ADD:
            return int(str(number) + str(operation.value1))
        case Op.MULT:
            return number * operation.value1
        case Op.DIV:
            return floor(number / operation.value1)
        case Op.REPLACE:
            str_rep = str(number)
            return int(str_rep.replace(str(operation.value1), str(operation.value2)))
        case Op.OCT:
            return to_octal(number)
        case Op.BKSP:
            str_rep = str(number)
            if len(str_rep) <= 1:
                return 0
            return int(str_rep[:-1])
    raise ValueError("Unknown")

def all_targets(operation_list: list[Operation], number=0, max_steps: int | None = 3, max_digits=4)->set[int]:
    visited: set[tuple[int, int | None]] = set()
    def all_targets_given_ops(number: int, max_steps: int | None, max_digits: int)->set[int]:
        nonlocal visited
        step = (number, max_steps)
        if step in visited:
            return set()
        visited.add(step)
        targets: set[int] = {number}
        if max_steps == 0:
            return targets
        for operation in operation_list:
            applied = perform_operation(number, operation)
            if applied > int("9"*max_digits):
                continue
            new_max_steps = max_steps-1 if max_steps else None
            if (applied, new_max_steps) in visited:
                children = {applied}
            else:
                children = all_targets_given_ops(applied, max_steps=new_max_steps, max_digits=max_digits)
            targets = targets.union(children)
        return targets
    return all_targets_given_ops(number, max_steps, max_digits)



def parse_operations(operation_string_list):
    ops = []
    for operation in operation_string_list:
        for i, regex in enumerate(regexes):
            match = regex.search(operation)

            if not match:
                continue
            groups = match.groups()
            op = Operation(Op(i+1), int(groups[0]) if len(groups) >= 1 else 0, int(groups[1]) if len(groups) >= 2 else 0)
            ops.append(op)
    return ops

def first():
    data = read_file("first")
    op_list = parse_operations(data.split(" "))
    outputs = all_targets(op_list)
    return sum(outputs)


def second():
    data = read_file("first")
    op_list = parse_operations(data.split(" "))
    outputs = all_targets(op_list, max_steps=None, max_digits=4)
    return sum(outputs)


def test_case(actual, expected):
    if str(actual) != str(expected):
        print(f"### TEST FAILED ###\n  ACTUAL: {actual}\nEXPECTED: {expected}")


def tests():
    test_case(to_octal(123), 173)
    test_case(to_octal(173), 255)
    op_list = parse_operations("[9] [*9] [/2] [1->9] [oct] [bksp]".split(" "))
    test_case(op_list, [
        Operation(Op(1), 9),
        Operation(Op(2), 9),
        Operation(Op(3), 2),
        Operation(Op(4), 1, 9),
        Operation(Op(5)),
        Operation(Op(6)),
    ])
    targets = all_targets(op_list)
    test_case(len(targets), 22)
    test_case(perform_operation(123, Operation(Op(1), 9)), 1239)
    test_case(perform_operation(123, Operation(Op(2), 11)), 1353)
    test_case(perform_operation(123, Operation(Op(3), 2)), 123//2)
    test_case(perform_operation(123, Operation(Op(4), 1, 9)), 923)
    test_case(perform_operation(123, Operation(Op(5))), 173)
    test_case(perform_operation(123, Operation(Op(6))), 12)
    test_case(sum(targets), 4268)
    expected = {
    0, 1, 2, 4, 5, 8, 9, 11, 13, 36, 40, 49, 81, 89, 99, 119, 121, 143, 729, 819, 891, 999
    }
    test_case(sorted(list(targets)), sorted(list(expected)))


    targets_2 = all_targets(op_list, max_steps=None, max_digits=4)
    test_case(sum(targets_2), 35332647)


if __name__ == "__main__":
    tests()
    print("First", first())
    print("Second", second())
