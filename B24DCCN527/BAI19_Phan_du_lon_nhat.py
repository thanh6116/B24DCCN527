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
