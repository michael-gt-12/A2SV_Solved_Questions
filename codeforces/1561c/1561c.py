t = int(input())
for _ in range(t):
    n = int(input())
    caves = []

    for _ in range(n):
        data = list(map(int, input().split()))
        k = data[0]
        monsters = data[1:]

        req = 0
        for j in range(k):
            req = max(req, monsters[j] - j + 1)

        caves.append((req, k))

    caves.sort()

    start_power = 0
    curr_power = 0

    for req, k in caves:
        if curr_power < req:
            diff = req - curr_power
            start_power += diff
            curr_power += diff
        
        curr_power += k

    print(start_power)