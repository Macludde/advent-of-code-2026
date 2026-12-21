def read_file(name):
    try:
        with open(f"data/{name}.txt", "r") as file:
            data = file.read()
        return data
    except FileNotFoundError:
        print(f"Error: file data/{name}.txt does not exist.")
        return ""


def check_length(barcode, pattern_length):
    if (pattern_length == len(barcode)):
        return True
    if (pattern_length <= 0):
        return False
    pattern = list(barcode[:pattern_length+1])
    for i in range(len(barcode)):
        pointer_i = i%pattern_length
        if barcode[i] == "?":
            continue
        if pattern[pointer_i] != barcode[i]:
            if pattern[pointer_i] == "?": # materialize
                pattern[pointer_i] = barcode[i]
            else: # breaks
                return False

    return True

def count_instructions_needed(barcode):
    for i in range(len(barcode)):
        if check_length(barcode, i):
            return i
    return len(barcode)

def first():
    data = read_file("first")
    lines = data.split("\n")
    return sum([count_instructions_needed(line) for line in lines])

def second():
    data = read_file("first")
    lines = data.split("\n")
    sequence = ''.join(lines)
    return count_instructions_needed(sequence)


def test_case(actual, expected):
    if str(actual) != str(expected):
        print(f"### TEST FAILED ###\n  ACTUAL: {actual}\nEXPECTED: {expected}")


def tests():

    test_case(count_instructions_needed("rgbrgbrgbr"), 3)
    test_case(count_instructions_needed("?rv"), 2)
    test_case(count_instructions_needed("o??v???y"), 5)
    test_case(count_instructions_needed("??bg?v??"), 4)
    test_case(count_instructions_needed("??b?????"), 1)
    test_case(count_instructions_needed("???"), 1)


if __name__ == "__main__":
    tests()
    print("First", first())
    print("Second", second())
