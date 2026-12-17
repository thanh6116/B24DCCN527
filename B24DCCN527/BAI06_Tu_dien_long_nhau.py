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
