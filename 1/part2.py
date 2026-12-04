from math import prod


input = open("input.txt").read()
numbers = [int(i) for i in input.split()]

counts = {}
smallest = []
for num in numbers:
    if num not in counts:
        counts[num] = 0
    counts[num] += 1

for num in counts:
    value_to_insert = (num, counts[num])
    print(value_to_insert)
    for i, small in enumerate(smallest):
        if value_to_insert[1] < small[1]:
            smallest[i] = value_to_insert
            value_to_insert = small
    if len(smallest) < 3:
        smallest.append(value_to_insert)

print(smallest)
total = prod([l[0] for l in smallest])

print(total)
