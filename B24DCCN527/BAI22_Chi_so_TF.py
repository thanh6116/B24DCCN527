from collections import Counter

n = int(input())
d = Counter()
tong = 0
for _ in range(n):
    a = input().split()
    d.update(a)
    tong += len(a)

for w in sorted(d, key=lambda w: (-d[w], w)):
    print(w, f'{d[w] / tong:.2f}')

# chữ x đặc biệt
# import sys
# if sys.stdin.isatty():
#     sys.stdin = open('icpc.inp', 'r')
#     sys.stdout = open('icpc.out', 'w')
# from math import *
# from collections import *
# from itertools import *
# input = lambda : sys.stdin.readline().strip()

# def tong(n):
#     s = 0
#     while n:
#         s += n % 10
#         n //= 10
#     return s

# def tich(n):
#     d = 1
#     while n:
#         d *= n % 10
#         n //= 10
#     return d

# test = 1

# def LonggVuz():
#     global test
#     print(f'Test #{test}:')
#     test += 1
#     n, d = map(int, input().split())
#     a = [0] * n
#     for i in range(n):
#         a[i] = list(map(int, input().split()))
#     cnt = 1
#     for i in range(n):
#         for j in range(n):
#             s = tong(a[i][j])
#             t = tich(a[i][j])
#             if (s and s % d == 0) or (t and t % d == 0):
#                 print(f'Vi tri thu {cnt}: ({i + 1}, {j + 1})')
#                 cnt += 1
#     return

# o = int(input())
# while o:
#     LonggVuz()
#     o -= 1
