t = int(input())
for _ in range(t):
    n, p = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    # Pair (cost, capacity) and sort by cost ascending
    residents = sorted(zip(b, a))

    # Pak Chanek must notify at least 1 person directly
    cost = p
    notified = 1

    for b_i, a_i in residents:
        # Stop if everyone is notified or direct sharing is cheaper/equal
        if notified == n or b_i >= p:
            break
        
        # Share with as many remaining residents as possible
        shares = min(a_i, n - notified)
        cost += shares * b_i
        notified += shares

    # If anyone is still not notified, Pak Chanek tells them directly
    cost += (n - notified) * p

    print(cost)