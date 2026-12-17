from decimal import Decimal as D

class SinhVien:
    def __init__(self, ten, cc, kt, btl, ck):
        self.ten = ten
        self.diem = (cc * D('0.1') + kt * D('0.1')
                     + btl * D('0.2') + ck * D('0.6'))

    def xep_loai(self):
        d = self.diem
        if d >= D('8.5'):
            return 'A', 'Gioi'
        if d >= 7:
            return 'B', 'Kha'
        if d >= D('5.5'):
            return 'C', 'Trung binh'
        if d >= 4:
            return 'D', 'Trung binh kem'
        return 'F', 'Kem'

ten = input()
cc, kt, btl, ck = (D(input()) for _ in range(4))
sv = SinhVien(ten, cc, kt, btl, ck)
chu, loai = sv.xep_loai()
print(sv.ten)
print(chu)
print(loai)
