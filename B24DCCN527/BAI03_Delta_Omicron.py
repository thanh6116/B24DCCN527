CHU_KY = 11  # Delta. Đổi thành 3 nếu làm Omicron.
t = int(input())
if not 1 <= t <= 10:
    print('INVALID INPUT')
else:
    for _ in range(t):
        n = int(input())
        if not 1 <= n <= 365:
            print('INVALID INPUT')
        else:
            print(2 ** (n // CHU_KY) - 1)
