from math import isqrt

def tong_uoc(n):
    if n <= 1:
        return 0
    tong = 1
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            tong += i
            if i != n // i:
                tong += n // i
    return tong

a, b = map(int, input().split())
if a > 0 and b > 0 and tong_uoc(a) == b and tong_uoc(b) == a:
    print('YES')
else:
    print('NO')
