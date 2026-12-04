from math import prod


input = open("input.txt").read()
numbers = [int(i) for i in input.split()]

counts = {}
largest = []
for num in numbers:
    if num not in counts:
        counts[num] = 0
    counts[num] += 1

for num in counts:
    value_to_insert = (num, counts[num])
    print(value_to_insert)
    for i, large in enumerate(largest):
        if value_to_insert[1] > large[1]:
            largest[i] = value_to_insert
            value_to_insert = large
    if len(largest) < 3:
        largest.append(value_to_insert)

print(largest)
total = prod([l[0] for l in largest])

print(total)
