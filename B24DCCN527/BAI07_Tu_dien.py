from decimal import Decimal, InvalidOperation

k = int(input())
if not 1 <= k <= 10:
    print('INVALID INPUT')
else:
    d = {}
    for _ in range(k):
        key, value = input().split(maxsplit=1)
        d[key] = value
    tong, tich = Decimal(0), Decimal(1)
    for value in d.values():
        try:
            x = Decimal(value)
            if x.is_finite():
                tong += x
                tich *= x
        except InvalidOperation:
            pass

    def dinh_dang(x):
        s = format(x, 'f')
        return s.rstrip('0').rstrip('.') if '.' in s else s

    print(dinh_dang(tong), dinh_dang(tich))
