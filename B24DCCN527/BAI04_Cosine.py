from math import sqrt

def cosine(a, b):
    tu = sum(x * y for x, y in zip(a, b))
    mau = sqrt(sum(x*x for x in a)) * sqrt(sum(y*y for y in b))
    return tu / mau if mau != 0 else 0.0

N = int(input())
n = int(input())
if N < 4 or not 1 <= n <= 1024:
    print('INVALID INPUT')
else:
    a = list(map(float, input().split()))
    ten = []
    diem = []
    for _ in range(N - 3):
        s = input().split()
        ten.append(s[0])
        b = list(map(float, s[1:]))
        diem.append(cosine(a, b))
    i = diem.index(max(diem))
    print(ten[i], [round(x, 4) for x in diem])
