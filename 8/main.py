from math import floor, sqrt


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

def index_same_as(index: int, seed_length: int)->int:
    # X = index, Z = seed_length
    X, Z = index, seed_length
    # f(X) = f(Y) -> character at index X is same as character at index Y
    # as long as X >= seed_length
    if index < seed_length:
        return index
    # Given some N, and P = (N*N+1)/2 + Z, where P < X < P+N. N represents the steps to go there
    # then Y = 2*N - (X-P) (which is between 2*N and N)
    # This represents that each step adds N+1 more characters than the last one.
    # I think easiest is just to find N. Since P < X < P+N, then:
    # (N*N+1)/2 + Z < X < (N*N+1)/2 + Z -> N^2+N < 2(X-Z) < N^2+2N -> N^2 < 2(X-Z)
    N = floor(sqrt(2*(X-Z))) # this is a first guess, it can be smaller but never larger
    while N >= 1:
        P = int((N*(N+1))/2) + Z
        if P > X:
            N -= 1
            continue
        return 2*N - (X-P)
    return 0 # N == 0 -> P = Z, which means X = Z

def get_char_at_index(seed, index):
    while index >= len(seed):
        index = index_same_as(index, len(seed))
    return seed[index]


def get_password(seed, start, length):
    password = [
        get_char_at_index(seed, start+i-1)
        for i in range(length)
    ]
    return ''.join(password)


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
    seed, start, length = parse_input(data)
    return get_password(seed, start+100000000000000, length)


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


    index_list = [
        0,1,2,3,4,0,2,1,4,3,2,6,5,4,3,8,7,6,5,4
    ]
    for i in range(len(index_list)):
        test_case(index_same_as(i, 5), index_list[i])
    test_case(get_char_at_index("abcde", 13), "e")
    test_case(get_password(seed, start+100000000000000, length), "edebcaac")


if __name__ == "__main__":
    tests()
    print("First", first())
    print("Second", second())
