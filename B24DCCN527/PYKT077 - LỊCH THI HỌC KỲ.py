from datetime import date, datetime
class ob:
    def __init__(self, code, name) -> None:
        self.code = code
        self.name = name
class ob2(ob):
    def __init__(self, i, o, arr) -> None:
        self.code = f'T{str(i).zfill(3)}'
        self.ocode = o.code
        self.name = o.name
        self.date = datetime.strptime(arr[1], '%d/%m/%Y')
        self.strdate = arr[1]
        self.h = datetime.strptime(arr[2], '%H:%M')
        self.strh = arr[2]
        self.group = arr[3]
    def __str__(self) -> str:
        return self.code + ' ' + self.ocode + ' ' + self.name + ' ' + self.strdate + ' ' + self.strh + ' ' + self.group
n, m = map(int, input().split())
a, arr = {}, []
for i in range(n):
    s = input()
    a[s] = ob(s, input())
for i in range(m):
    line = input().split()
    arr.append(ob2(i+1, a[line[0]], line))
for i in sorted(arr, key=lambda x: (x.date, x.h, x.ocode)): print(i)

#  đếm cặp khác nhau
# import os, sys
# if os.path.exists('Accepted.py'):
#     sys.stdin = open('icpc.inp', 'r')
#     sys.stdout = open('icpc.out', 'w')
# from math import *
# from collections import *
# from itertools import *

# def LonggVuz():
#     n = int(input())
#     a = list(map(int, input().split()))
#     d = defaultdict(int)
#     res = n * (n - 1) // 2
#     for i in range(n):
#         res -= d[a[i]]
#         d[a[i]] += 1
#     print(res)
#     return

# o = int(input())
# while o:
#     LonggVuz()
#     o -= 1


# nén xâu
# import os, sys
# if os.path.exists('Accepted.py'):
#     sys.stdin = open('icpc.inp', 'r')
#     sys.stdout = open('icpc.out', 'w')
# from math import *
# from collections import *
# from itertools import *

# def LonggVuz():
#     a = input()
#     for i in range(len(a)):
#         t = a[:i+1:]
#         s = t
#         k = 1
#         while len(t) < len(a):
#             t += s
#             k += 1
#         if t == a:
#             print(k, s, sep = '')
#             return
#     return

# o = int(input())
# while o:
#     LonggVuz()
#     o -= 1
