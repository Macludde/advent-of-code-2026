from math import floor, sqrt

def read_file(name):
    try:
        with open(f"data/{name}.txt", "r") as file:
            data = file.read()
        return data
    except FileNotFoundError:
        print(f"Error: file data/{name}.txt does not exist.")
        return ""

def add_to_graph(graph, source, targets):
    if source not in graph:
        graph[source] = []
    graph[source] += targets
    #graph[source] = sorted(set(graph[source])) # can maybe drop?


type Graph = dict[int, list[int]]
def build_graph(connections):
    graph: Graph = {}
    for connection in connections:
        if len(connection.strip()) == 0:
            continue
        source, targets = connection.strip().split("-")
        source = int(source)
        targets = [int(t) for t in targets.split(",")]
        add_to_graph(graph, source, targets)
        for target in targets:
            add_to_graph(graph, target, [source])
    return graph

def corners(graph: Graph)->set[int]:
    corners = set()
    for node in graph:
        if len(graph[node]) == 2:
            corners.add(node)
    return corners

def calculate_distances(graph):
    return distance_between(graph, corners(graph))

def distance_between(graph, sources, target=None):
    visited = set()
    current = set()
    next = set()
    distances = {}
    last_added = None
    distance = 0
    for s in sources:
        visited.add(s)
        next.add(s)
        distances[s] = 0
        last_added = s
    # corners added
    while len(next) > 0:
        current = next
        next = set()
        distance += 1
        for node in current:
            targets = graph[node]
            for node in targets:
                if node in visited:
                    continue
                if node == target:
                    return distances, node, distance
                next.add(node)
                visited.add(node)
                distances[node] = distance
                last_added = node

    return distances, last_added, None

def unfold(graph)-> tuple[list[list[int]], dict[int, tuple[int,int]]]:
    items = len(graph)
    n = floor(sqrt(items))
    one_corner = corners(graph).pop()
    placed = set()
    assert n*n == items
    matrix = [[-1] * n for _ in range(n)]
    def get_pos(pos):
        return matrix[pos[0]][pos[1]]
    def set_pos(pos, value):
        placed.add(value)
        matrix[pos[0]][pos[1]] = value
    set_pos((0,0),one_corner)
    placed.add(one_corner)
    for i in range(1,2*n):
        for j in range(i+1):
            x, y = i-j, j
            if x >= n or y >= n:
                continue
            if x == 0:
                possibilities = graph[get_pos((x,y-1))]
                possibilities = [p for p in possibilities if p not in placed and len(graph[p]) < 4]
                set_pos((x,y), possibilities[0])
            elif y == 0:
                possibilities = graph[get_pos((x-1,y))]
                possibilities = [p for p in possibilities if p not in placed and len(graph[p]) < 4]
                set_pos((x,y), possibilities[-1])
            else:
                possibilities_left = graph[get_pos((x-1,y))]
                possibilities_top = graph[get_pos((x,y-1))]
                possibilities = [p for p in possibilities_left if p in possibilities_top and p not in placed]
                assert len(possibilities) == 1
                set_pos((x,y), possibilities[0])
    index: dict[int, tuple[int,int]] = {}
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            index[matrix[i][j]] = (i,j)

    return matrix, index


def in_center(connections):
    graph = build_graph(connections)
    distances, last_added, _ = calculate_distances(graph)
    return last_added

def first():
    data = read_file("first")
    lines = data.split("\n")
    return in_center(lines)

def possible_coordinates(point, distance):
    return [
        (point[0] + x, point[1] + y) for x in range(-distance, distance+1) for y in range(-distance, distance+1) if abs(x) + abs(y) == distance
    ]

def distance(coord1, coord2):
    return abs(coord2[0]-coord1[0]) + abs(coord2[1]-coord1[1])

def failed_second_distance_based():
    data = read_file("first")
    lines = data.split("\n")
    graph = build_graph(lines)
    distances = distance_between(graph, [1], 2026)[2], distance_between(graph, [2], 2026)[2], distance_between(graph, [3], 2026)[2]
    coordinates = [
        (47,30),
        (29,59),
        (56,35)
    ]
    targets = [
        set(possible_coordinates(coordinates[i], distances[i])) for i in range(3)
    ]
    output = ""
    common = [x for x in targets[0] if x in targets[1] and x in targets[2]]
    print(distances)
    print(common)
    print([[distance(c, coordinates[i]) for i in range(3)] for c in common])
    all_targets = set(list(targets[0]) + list(targets[1]) + list(targets[2]))
    all_targets_x = [t[0] for t in all_targets]
    all_targets_y = [t[1] for t in all_targets]

    for i in range(min(all_targets_y), max(all_targets_y)):
        for j in range(min(all_targets_x), max(all_targets_x)):
            if (i,j) in coordinates:
                output += "X"
            elif (i,j) in common:
                output += "C"
            elif (i,j) in all_targets:
                output += "."
            else:
                output += " "
        output += "\n"
    print(output)
    return ""

def new_coord(original, basis, vector):
    return (original[0]*vector[0]+basis[0], original[1]*vector[1]+basis[1])

def calculate_coord_system(matrix, index, points: list[tuple[int, tuple[int,int]]]):
    o1 = index[points[0][0]]
    p1 = points[0][1]
    o2 = index[points[1][0]]
    p2 = points[1][1]
    o3 = index[points[2][0]]
    p3 = points[2][1]
    # possible vectors = (1,1), (1, -1), (-1, -1), (-1, 1)
    for vector in [(1,1), (1,-1), (-1, -1), (-1, 1)]:
        basis = (p1[0]-o1[0]*vector[0], p1[1]-o1[1]*vector[1])
        if new_coord(o2, basis, vector) != p2:
           continue
        if new_coord(o3, basis, vector) != p3:
           continue
        return basis, vector
    return (-1, -1), (-1, -1)

def mirror(matrix, index):
    return matrix, index

def second():
    data = read_file("first")
    lines = data.split("\n")
    graph = build_graph(lines)
    matrix, index = unfold(graph)
    basis, vector = calculate_coord_system(matrix, index, [(1, (47,30)),(2, (29,59)), (3,(56,35))])
    return new_coord(index[2026], basis, vector)

def test_case(actual, expected):
    if str(actual) != str(expected):
        print(f"### TEST FAILED ###\n  ACTUAL: {actual}\nEXPECTED: {expected}")


def tests():
    input = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
    graph = build_graph(input.split("\n"))
    matrix, index = unfold(graph)
    distances, last_added, _ = calculate_distances(graph)

    test_case(sorted(graph[1]), [3,4,6])
    test_case(sorted(graph[6]), [1, 5, 8, 9])
    test_case(sorted(graph[9]), [2, 4, 6])
    test_case(last_added, 6)
    test_case(distances[1], 1)
    test_case(distances[6], 2)
    test_case(in_center(input.split("\n")), 6)


if __name__ == "__main__":
    tests()
    print("First", first())
    print("Second", second())
