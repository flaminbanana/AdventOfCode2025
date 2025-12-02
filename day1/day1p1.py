with open ("input.txt") as f:
    lines = f.readlines()

count = 0
index = 50

for line in lines:
    increment = int(line[1:])
    if line[0] == "L":
        index = (index - increment)%100
    elif line[0] == "R":
        index = (index + increment)%100
    if index == 0:
        count += 1

print(count)