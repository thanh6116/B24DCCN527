from math import sqrt

def euclidean(a, b):
    return sqrt(sum((x-y)**2 for x, y in zip(a, b)))

N = int(input())
n = int(input())
if N < 4 or not 1 <= n <= 1024:
    print('INVALID INPUT')
else:
    a = list(map(float, input().split()))
    ten = []
    kc = []
    for _ in range(N - 3):
        s = input().split()
        ten.append(s[0])
        b = list(map(float, s[1:]))
        kc.append(euclidean(a, b))
    i = kc.index(min(kc))
    print(ten[i], [round(x, 4) for x in kc])
