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
