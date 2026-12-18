"""Chạy file rồi nhập số bài, hoặc dùng lệnh python Tong_hop_Python.py 02."""
import sys


# Bài 02 - Jaccard
def bai02():
    def tao_tap(s):
        ket_qua = set()             
        s_thuong = s.lower()        
    
        for c in s_thuong:          
        
            if not c.isspace() and c not in '.,?':
                ket_qua.add(c)   
            
        return ket_qua

    a = tao_tap(input())
    b = tao_tap(input())
    if not (a | b):
        print('1.00')
    else:
        print(f'{len(a & b) / len(a | b):.2f}')



    # t = int(input())

    # for _ in range(t):
    #     vec1 = list(map(int, input().split()))
    #     vec2 = list(map(int, input().split()))
    
    #     if len(vec1) != len(vec2):
    #         print("INVALID")
    #     else:
    #         set1 = set(vec1)
    #         set2 = set(vec2)
        
    #         giao = len(set1 & set2)
    #         hop = len(set1 | set2)
        
    #         if hop == 0:
    #             print("0.00000")
    #         else:
    #             print(f"{giao / hop:.5f}")


# Bài 04 - Cosine
def bai04():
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


# Bài 06 - Từ điển lồng nhau
def bai06():
    N, K = map(int, input().split())
    if not (1 <= N <= 70 and 1 <= K <= min(N, 5)):
        print('INVALID INPUT')
    else:
        ds = {}
        for i in range(N):
            ten, diem = input().rsplit(maxsplit=1)
            ds[i] = {'ten': ten, 'diem': float(diem)}
        a = sorted(ds.values(), key=lambda x: (-x['diem'], x['ten']))
        print(*(x['ten'] for x in a[:K]))


# Bài 07 - Từ điển
def bai07():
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


# Bài 08 - Monthly salary
def bai08():
    from decimal import Decimal as D

    def tinh_thue(t):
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


# Bài 09 - Haversine
def bai09():
    from math import sin, cos, asin, sqrt

    lon1, lat1 = map(float, input().split())
    lon2, lat2 = map(float, input().split())

    # Cách này khớp output mẫu của tài liệu D19.
    R = 6371
    a = (sin((lat2 - lat1) / 2) ** 2 + cos(lat1) * cos(lat2) * sin((lon2 - lon1) / 2) ** 2)
    a = max(0.0, min(1.0, a))
    d = 2 * R * asin(sqrt(a))
    print(f'{d:.2f}')


# Bài 11 - Cặp số thân thiết
def bai11():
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


# Bài 12 - Danh sách tuples
def bai12():
    n = int(input())
    d = {}
    for _ in range(n):
        a = list(map(int, input().split()))
        if a[0] not in d:
            d[a[0]] = []
        d[a[0]].extend(a[1:])

    ans = []
    for k, v in d.items():
        ans.append(tuple([k] + v))
    print(ans)


# Bài 13 - Quy đổi điểm
def bai13():
    class SinhVien:
        def __init__(self, ten, cc, kt, btl, ck):
            self.ten = ten
            self.diem = cc * 0.1 + kt * 0.1 + btl * 0.2 + ck * 0.6

        def xep_loai(self):
            d = self.diem
            if d >= 8.5:
                return 'A', 'Gioi'
            if d >= 7:
                return 'B', 'Kha'
            if d >= 5.5:
                return 'C', 'Trung binh'
            if d >= 4:
                return 'D', 'Trung binh kem'
            return 'F', 'Kem'


    ten = input()
    cc, kt, btl, ck = (float(input()) for _ in range(4))
    sv = SinhVien(ten, cc, kt, btl, ck)
    chu, loai = sv.xep_loai()
    print(sv.ten)
    print(chu)
    print(loai)


# Bài 14 - First second last
def bai14():
    t = int(input())
    for _ in range(t):
        s = input().lower()
        pos = []
        for i, c in enumerate(s):
            if c == 't':
                pos.append(i)
        if len(pos) == 0:
            print(-1)
        elif len(pos) == 1:
            print(pos[0])
        else:
            print(pos[0], pos[1], pos[-1])


# Bài 15 - Euclidean
def bai15():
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


# Bài 16 - Monthly tax
def bai16():
    def tinh_thue(t):
        if t <= 0:
            return 0.0
        if t <= 5000000:
            return t * 0.05
        if t <= 10000000:
            return t * 0.10 - 250000
        if t <= 18000000:
            return t * 0.15 - 750000
        if t <= 32000000:
            return t * 0.20 - 1650000
        if t <= 52000000:
            return t * 0.25 - 3250000
        if t <= 80000000:
            return t * 0.30 - 5850000
        return t * 0.35 - 9850000


    N = int(input())
    if not 1 <= N <= 10:
        print('INVALID INPUT')
    else:
        for _ in range(N):
            m, n = map(float, input().split())
            if m < 1000 or n < 1000:
                print('INVALID INPUT')
                continue
            bh = n * 0.105
            thue = tinh_thue(m - 11000000 - bh)
            print(f'{bh:.2f} {thue:.2f}')


# Bài 17 - Tuyển nhân viên
def bai17():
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


# Bài 18 - Tách chuỗi
def bai18():
    a = input().split()
    if a:
        dai = max(map(len, a))
        ngan = min(map(len, a))

        for w in sorted(w for w in a if len(w) == dai):
            print(w, len(w))
        if ngan != dai:
            for w in sorted(w for w in a if len(w) == ngan):
                print(w, len(w))


# Bài 19 - Phần dư lớn nhất
def bai19():
    K, M = map(int, input().split())
    if not (1 <= K <= 7 and 1 <= M <= 1000):
        print('INVALID INPUT')
    else:
        dp = {0}
        ok = True
        for _ in range(K):
            a = list(map(int, input().split()))
            n = a[0]
            if not 1 <= n <= 7 or len(a) != n + 1:
                ok = False
            elif ok:
                binh_phuong = {x*x % M for x in a[1:]}
                dp = {(r + x) % M for r in dp for x in binh_phuong}
        if ok:
            print(max(dp))
        else:
            print('INVALID INPUT')


# Bài 20 - Frequent word
def bai20():
    a = input().split()
    if a:
        max_len = len(a[0])
        min_len = len(a[0])
        for w in a:
            if len(w) > max_len:
                max_len = len(w)
            if len(w) < min_len:
                min_len = len(w)

        tu_dai = []
        tu_ngan = []
        for w in a:
            if len(w) == max_len:
                tu_dai.append(w)
            if len(w) == min_len:
                tu_ngan.append(w)

        for w in sorted(tu_dai):
            print(w, max_len)
        if min_len != max_len:
            for w in sorted(tu_ngan):
                print(w, min_len)


# Bài 21 - Phân phối nhị thức
def bai21():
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


# Bài 22 - Chỉ số TF
def bai22():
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


# Bài 23 - ICPC0107 - THAY ĐỔI CHỮ SỐ
def bai23():
    t = int(input())

    for _ in range(t):
        a, b = input().split()
        x = input().split()

        if len(x) == 2:
            x1, x2 = x
        else:
            x1 = x[0]
            x2 = input()

        if a > b:
            a, b = b, a

        nho = int(x1.replace(b, a)) + int(x2.replace(b, a))
        lon = int(x1.replace(a, b)) + int(x2.replace(a, b))

        print(nho, lon)


# Bài 24 - PY01022 - TỔNG CHỮ SỐ
def bai24():
    s = input().strip()

    if not s : print("0")
    else:
        ans = sum(int(c) for c in s)
        kq = 1
        while ans >=10:
            ss = 0
            while ans > 0:
                ss += ans%10
                ans//=10
            ans = ss
            kq += 1
        print(kq)


# Bài 25 - PY01050 - KÝ TỰ A – B – C
def bai25():
    def sinh(s, k):
        if len(s) == k:
            a = s.count("A")
            b = s.count("B")
            c = s.count("C")

            if a >= 1 and a <= b <= c:
                print(s)
            return

        for i in "ABC":
            sinh(s + i, k)


    n = int(input())

    for i in range(3, n + 1):
        sinh("", i)


# Bài 26 - PY02011 - BIẾN ĐỔI VỀ DÃY BẰNG NHAU
def bai26():
    n, a = int(input()), list(map(int, input().split()))
    ind, Min = 0, 100000000
    for i in range(n):
        sum = 0
        for j in range(n):
            sum += abs(a[i]-a[j])
        if sum < Min:
            ind = i
            Min = sum
    print(Min, a[ind])


# Bài 27 - PY03008 - ĐỒ THỊ HÌNH SAO
def bai27():
    n = int(input())
    a = [0] * (n + 1)
    for i in range(n - 1):
        x, y = map(int, input().split())
        a[x] += 1
        a[y] += 1
    dem = 0
    for i in range(1, n + 1):
        if a[i] == 1:
            dem += 1
    if dem == n - 1:
        print("Yes")
    else:
        print("No")


# Bài 28 - PYKT038 - HỆ CƠ SỐ 8
def bai28():
    def doi(s):
        tong = 0
        for i in s:
            tong = tong * 2 + int(i)
        return str(tong)


    s = input()
    kq = ""

    while len(s) > 0:
        a = s[-3:]
        kq = doi(a) + kq
        s = s[:-3]

    print(kq)


# Bài 29 - PYKT077 - LỊCH THI HỌC KỲ
def bai29():
    from datetime import datetime

    class MonThi:
        def __init__(self, idx, ma_mon, ten_mon, ngay, gio, nhom):
            self.ma = f"T{idx:03d}"
            self.ma_mon = ma_mon
            self.ten_mon = ten_mon
            self.ngay = datetime.strptime(ngay, "%d/%m/%Y")
            self.gio = datetime.strptime(gio, "%H:%M")
            self.str_ngay = ngay
            self.str_gio = gio
            self.nhom = nhom
        def __str__(self):
            return f"{self.ma} {self.ma_mon} {self.ten_mon} {self.str_ngay} {self.str_gio} {self.nhom}"

    n, m = map(int, input().split())
    mon_hoc = {input(): input() for _ in range(n)}

    ds = []
    for i in range(1, m + 1):
        ma_mon, ngay, gio, nhom = input().split()
        ds.append(MonThi(i, ma_mon, mon_hoc[ma_mon], ngay, gio, nhom))

    ds.sort(key=lambda x: (x.ngay, x.gio, x.ma_mon))
    for item in ds: print(item)


# Bài 30 - PYKT080 - THỐNG KÊ DỊCH TỄ
def bai30():
    n, m = map(int, input().split())
    a = []
    for i in range(n):
        a.append(list(map(int, input().split())))
    mark = [[0] * m for i in range(n)]
    s = 0
    for i in range(n):
        for j in range(m):
            if a[i][j] == -1:
                for x in range(i - 1, i + 2):
                    for y in range(j - 1, j + 2):
                        if 0 <= x < n and 0 <= y < m:
                            if x == i and y == j:
                                continue
                            if mark[x][y] == 0:
                                s += a[x][y]
                                mark[x][y] = 1
    print(s)


# Bài 31 - PYKT084 - CÂU HỎI THEO CHỦ ĐỀ - 1
def bai31():
    a = []
    for i in range(int(input())): a.append(input())
    while len(a)>0:
        s = len(a)
        for i in range(len(a)):
            if a[i]=='':
                s = i
                break
        print(f'{a[0]}: {s-1}')
        a = a[s+1:]


# Bài 32 - PYKT092 - ĐIỂM TUYỂN SINH
def bai32():
    class ThiSinh:
        def __init__(self, i, ten, diem, dt, kv):
            self.ma = "TS%02d" % i
            self.ten = " ".join(ten.split()).title()
            self.tong = diem

            if kv == "1":
                self.tong += 1.5
            elif kv == "2":
                self.tong += 1.0
            if dt.lower() != "kinh":
                self.tong += 1.5
            if self.tong >= 20.5:
                self.kq = "Do"
            else:
                self.kq = "Truot"
        def __str__(self):
            return f"{self.ma} {self.ten} {self.tong:.1f} {self.kq}"

    n = int(input())
    a = []

    for i in range(n):
        ten = input().strip()
        diem = float(input())
        dt = input().strip()
        kv = input().strip()
        ts = ThiSinh(i + 1, ten, diem, dt, kv)
        a.append(ts)

    a.sort(key=lambda x: -x.tong)
    for x in a: print(x)


# Bài 33 - Ký tự lặp và không lặp
def bai33():
    t = int(input())
    for _ in range(t):
        s = input().strip()
        res = []
        ans = []

        for c in set(s):
            x = s.count(c)
            if x == 1:
                res.append(c)
            else:
                ans.append(c)
        res.sort()
        ans.sort()

    

        print("".join(res) if res else "NONE") 
        print("".join(ans) if ans else "NONE")


# Bài 34 - Kiểm tra mật khẩu
def bai34():
    def check(s):
        if not 6<=len(s)<=12:
            return False
        hoa, thuong, cs, db = False , False , False , False
        for i in range(len(s)):
            if s[i].isdigit():
                cs = True
            elif s[i].islower():
                thuong = True
            elif s[i].isupper():
                hoa = True
            elif s[i] in "$#@!":
                db = True

        return hoa and thuong and cs and db 

    s = input().strip()
    a = s.split(",")
    res = []
    ans = -1

    for x in a:
        if check(x):
            res.append(x)
            ans = 1

    if ans == 1:
        print(",".join(res))
    else:
        print("INVALID PASSWORD")


# Bài 35 - Từ điển (add và tra cứu)
def bai35():
    q = int(input())
    d = {}

    for _ in range(q):
        a = input().split(maxsplit=2)

        if a[0] == "add":
            d[a[1]] = a[2]
        else:
            if a[1] in d:
                print(d[a[1]])
            else:
                print("Not found")
