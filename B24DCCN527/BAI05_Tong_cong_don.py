n = int(input())
a = list(map(int, input().split()))
prefix = 0
tong = 0
tich = 1
for x in a:
    prefix += x
    tong += prefix
    tich *= prefix
print(tong, tich)
