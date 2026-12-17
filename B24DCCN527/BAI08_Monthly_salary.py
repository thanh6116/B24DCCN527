from decimal import Decimal as D

def tinh_thue(t):
    # Công thức lũy tiến rút gọn theo bảng của đề (đơn vị đồng).
    if t <= 0:
        return D(0)
    if t <= 5000000:
        return t * D('0.05')
    if t <= 10000000:
        return t * D('0.10') - 250000
    if t <= 18000000:
        return t * D('0.15') - 750000
    if t <= 32000000:
        return t * D('0.20') - 1650000
    if t <= 52000000:
        return t * D('0.25') - 3250000
    if t <= 80000000:
        return t * D('0.30') - 5850000
    return t * D('0.35') - 9850000

N = int(input())
if not 1 <= N <= 10:
    print('INVALID INPUT')
else:
    for _ in range(N):
        m, n = map(D, input().split())
        if m < 1000 or n < 1000:
            print('INVALID INPUT')
            continue
        bh = n * D('0.105')
        thue = tinh_thue(m - 11000000 - bh)
        doan_phi = n * D('0.01')
        print(int(m - bh - doan_phi - thue))
