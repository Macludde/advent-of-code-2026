input = open("input.txt").read()
map = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def calc_steps(step_order):
    steps = [map[s] for s in step_order]
    distance = 0
    current_step = map['r']
    for next_step in steps:
        if next_step > current_step:
            distance += next_step - current_step
        else:
            distance += 6 - (next_step - current_step)
        current_step = next_step
    return distance

print(calc_steps("roygbv"))
print(calc_steps("vbgyor"))
print(calc_steps("vvvvvv"))
print(calc_steps(input.strip()))
