def read_file(name):
    try:
        with open(f"data/{name}.txt", "r") as file:
            data = file.read()
        return data
    except FileNotFoundError:
        print(f"Error: file data/{name}.txt does not exist.")
        return ""

def parse_input(input)->tuple[str, int, int]:
    seed, start, length = [i.strip() for i in input.split("\n") if len(i.strip()) > 0]
    seed = seed[len("Seed: "):]
    start = int(start[len("Password start: "):])
    length = int(length[len("Password length: "):])
    return seed, start, length

# step = 1,2,3...
def perform_step(password: str, step: int):
    new_password = password
    new_characters = list(password[(step-1):(step+step-1)])
    new_characters.reverse()
    return new_password + ''.join(new_characters)

def first():
    data = read_file("first")
    seed, start, length = parse_input(data)
    necessary_length = start + length
    password = seed
    step = 1
    while len(password) < necessary_length:
        password = perform_step(password, step)
        step += 1
    return password[start-1:start-1+length]


def second():
    data = read_file("first")
    return ""


def test_case(actual, expected):
    if str(actual) != str(expected):
        print(f"### TEST FAILED ###\n  ACTUAL: {actual}\nEXPECTED: {expected}")


def tests():
    input = """
Seed: abcde
Password start: 60
Password length: 8"""
    seed, start, length = parse_input(input)
    test_case((seed, start, length), ("abcde", 60, 8))
    test_case(perform_step("abcde", 1), "abcdea")
    test_case(perform_step("abcdea", 2), "abcdeacb")
    test_case(perform_step("abcdeacb", 3), "abcdeacbedc")
    test_case(perform_step("abcdeacbedc", 4), "abcdeacbedccaed")

if __name__ == "__main__":
    tests()
    print("First", first())
    print("Second", second())
