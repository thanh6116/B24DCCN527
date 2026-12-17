from math import comb

t = int(input())
for _ in range(t):
    a, b, c = input().split()
    n, p, x = int(a), float(b), int(c)
    if not 0 <= x <= n:
        ans = 0
    else:
        ans = comb(n, x) * p**x * (1-p)**(n-x)
    print(f'{ans:.6f}')
