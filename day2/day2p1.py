with open("input.txt") as f:
    raw = f.read().strip()

parts = [p.strip() for p in raw.split(",")]
ranges = []

for p in parts:
    a, b = p.split("-")
    ranges.append([int(a), int(b)])

res = 0

for numRange in ranges:
    for i in range(numRange[0], numRange[1]+1):
        s = str(i)
        n = len(s)
        if n%2 != 0:
            continue
        elif s[:n//2] == s[n//2:]:
            res += i

print(res)
    