input = open("input.txt").read()
map = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def calc_length(steps):
    distance = 0
    current_step = map['r']
    for next_step in steps:
        if next_step > current_step:
            distance += next_step - current_step
        else:
            distance += 6 - current_step + next_step
        current_step = next_step
    return distance

def calc_steps(step_order):
    steps = [map[s] for s in step_order]
    return calc_length(steps)

def longest_distance(step_order):
    counts = [0]*6
    steps = [map[s] for s in step_order]
    for step in steps:
        counts[step] += 1
    distance = 6*counts[0]
    for i in range(5):
        index = 5-i
        distance += index*counts[index]

    return distance


print(longest_distance("vrvbvg"), 33)
print(longest_distance("groovyyoyo"), 55)
print(longest_distance("roygbvroygbvroygbv"), 103)
print(longest_distance(input.strip()))
