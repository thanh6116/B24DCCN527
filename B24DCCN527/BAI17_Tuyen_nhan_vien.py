def chuan_hoa(d):
    return d / 10 if d > 10 else d

def xep_loai(d):
    if d < 5:
        return 'TRUOT'
    if d < 8:
        return 'CAN NHAC'
    if d <= 9.5:
        return 'DAT'
    return 'XUAT SAC'

n = int(input())
ds = []
for _ in range(n):
    ten = input()
    lt = chuan_hoa(float(input()))
    th = chuan_hoa(float(input()))
    tb = (lt + th) / 2
    ds.append((ten, tb, xep_loai(tb)))

ds.sort(key=lambda x: (-x[1], x[0]))
for ten, tb, loai in ds:
    print(ten, f'{tb:.2f}', loai)
