with open("input.txt") as f:
    raw = f.read().strip()

parts = [p.strip() for p in raw.split(",")]
ranges = []

for p in parts:
    a, b = p.split("-")
    ranges.append([int(a), int(b)])

res = 0

def isInvalid(s):
    n = len(s)
    for lengthPattern in range(1, n // 2 + 1):
        if n % lengthPattern == 0: 
            pattern = s[:lengthPattern]
            repetitions = n // lengthPattern
            if repetitions >= 2 and pattern * repetitions == s:
                return True
    return False

for numRange in ranges:
    for i in range(numRange[0], numRange[1]+1):
        s = str(i)
        if isInvalid(s):
            res += i

print(res)
    