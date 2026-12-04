def read_file(name):
    try:
        with open(f"data/{name}.txt", "r") as file:
            data = file.read()
        return data
    except FileNotFoundError:
        print(f"Error: file data/{name}.txt does not exist.")
        return ""


def first():
    data = read_file("first")
    return ""


def second():
    data = read_file("first")
    return ""


def test_case(actual, expected):
    if str(actual) != str(expected):
        print(f"### TEST FAILED ###\n  ACTUAL: {actual}\nEXPECTED: {expected}")


def tests():
    test_case("", "")


if __name__ == "__main__":
    tests()
    print("First", first())
    print("Second", second())
