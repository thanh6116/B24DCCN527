from math import isclose

class TamGiac:
    def __init__(self, a, b, c):
        self.a, self.b, self.c = sorted([a, b, c])

    def vuong(self):
        a, b, c = self.a, self.b, self.c
        return a > 0 and a + b > c and isclose(a*a + b*b, c*c)

    def chu_vi(self):
        return self.a + self.b + self.c

    def dien_tich(self):
        return self.a * self.b / 2

a, b, c = map(float, input().split())
tg = TamGiac(a, b, c)
if tg.vuong():
    print(f'{tg.chu_vi():g} {tg.dien_tich():g}')
else:
    print('INVALID')
