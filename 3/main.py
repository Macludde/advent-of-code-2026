from itertools import count


def read_file(name):
    try:
        with open(f"data/{name}.txt", "r") as file:
            data = file.read()
        return data
    except FileNotFoundError:
        print(f"Error: file data/{name}.txt does not exist.")
        return ""

def clean_map(map):
    lines = map.split("\n")
    lines = [line.strip() for line in lines if len(line) > 0]
    return lines

def map_to_matrix(map):
    clean_lines = clean_map(map)
    matrix = [[]]*len(clean_lines)
    for i, line in enumerate(clean_lines):
        matrix[i] = [1 if char == '#' else 0 for char in line]
    return matrix


def count_trees(map):
    forest = map_to_matrix(map)
    squares = 0
    for y in range(len(forest)):
        for x in range(len(forest[y])):
            cell = forest[y][x]
            if cell == 0:
                continue
            # we have found a tree at x, y
            max_size = min(len(forest)-y, len(forest[y])-x)

            for n in range(1,max_size):
                if forest[y][x+n] == 1 and forest[y+n][x+n] == 1 and forest[y+n][x] == 1:
                    # square!
                    squares += 1
    return squares


def count_trees_with_rotation(map):
    forest = map_to_matrix(map)
    squares = 0
    for y in range(len(forest)):
        for x in range(len(forest[y])):
            cell = forest[y][x]
            if cell == 0:
                continue
            # we have found a tree at x, y
            max_size_horizontal = len(forest[y])-x
            max_size_vertical = len(forest)-y

            for n in range(1,max_size_horizontal):
                for m in range(max_size_vertical):
                    if y+m+n >= len(forest) or x-m < 0 or x+n-m < 0:
                        continue
                    if forest[y+m][x+n] == 1 and forest[y+m+n][x+n-m] == 1 and forest[y+n][x-m] == 1:
                        print(y,x,m,n)
                        # square!
                        squares += 1
    return squares

def first():
    data = read_file("first")
    return count_trees(data)


def second():
    data = read_file("first")
    return count_trees_with_rotation(data)


def test_case(actual, expected):
    if str(actual) != str(expected):
        print(f"### TEST FAILED ###\n  ACTUAL: {actual}\nEXPECTED: {expected}")


def tests():
    test_case(map_to_matrix("""#...#
    .....
    .....
    .....
    #...#"""), [[1,0,0,0,1],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[1,0,0,0,1]])
    test_case(count_trees("""#...#
    .....
    .....
    .....
    #...#"""), 1)
    test_case(count_trees(""".#..#
    .....
    .....
    .#..#
    ....."""), 1)
    test_case(count_trees(""".....
    .....
    .##..
    .##..
    ....."""), 1)
    test_case(count_trees("""#.###
    .##.#
    ##.##
    .#.#.
    .##.#"""), 1)
    test_case(count_trees("""#..#
    .##.
    .##.
    #..#"""), 2)
    test_case(count_trees("""#...#
    .....
    ..#.#
    .....
    #.#.#"""), 2)
    test_case(count_trees("""#...#
    .....
    ..#.#
    .....
    #.#.#"""), 2)
    test_case(count_trees("""#...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#"""), 2)
    test_case(count_trees(""".##..
    .##.#
    .....
    #.##.
    ..##."""), 2)
    test_case(count_trees("""#.#.#
    .....
    #.#.#
    .....
    #.#.#"""), 5)
    test_case(count_trees("""#####
    #####
    #####
    #####
    #####"""), 30)
    test_case(count_trees_with_rotation(""".#...
    ....#
    .....
    #....
    ...#."""), 1)
    test_case(count_trees_with_rotation("""..#..
    .....
    #...#
    .....
    ..#.."""), 1)
    test_case(count_trees_with_rotation("""....#..
    .......
    #......
    .......
    ......#
    .......
    ..#...."""), 1)
    test_case(count_trees_with_rotation("""#..#..#
    .......
    .......
    #..#..#
    .......
    .......
    #..#..#"""), 6)
    test_case(count_trees_with_rotation("""..#....
    ....#..
    .#....#
    ...#...
    #....#.
    ..#....
    ....#.."""), 6)
    test_case(count_trees_with_rotation("""#.###
    .##.#
    ##.##
    .#.#.
    .##.#"""), 5)
    test_case(count_trees_with_rotation("""#####
    #####
    #####
    #####
    #####"""), 196)


if __name__ == "__main__":
    test_case(count_trees_with_rotation("""...#.
    ..#.#
    ...#.
    .....
    ....."""), 1)
    test_case(count_trees_with_rotation("""#####
    #####
    #####
    #####
    #####"""), 196)
    #tests()
    #print("First", first())
    #print("Second", second())
