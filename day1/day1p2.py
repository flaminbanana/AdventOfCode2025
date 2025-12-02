with open ("input.txt") as f:
    lines = f.readlines()

count = 0
index = 50

for line in lines:
    increment = int(line[1:])
    if line[0] == "L":
        if index == 0:
            indexDist = 100
        else:
            indexDist = index
        if increment >= indexDist:
            count += 1
            count += (increment - indexDist) // 100
        index = (index - increment)%100
    elif line[0] == "R":
        count += (index + increment)//100
        index = (index + increment)%100

print(count)
