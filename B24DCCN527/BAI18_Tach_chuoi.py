a = input().split()
if a:
    dai = max(map(len, a))
    ngan = min(map(len, a))

    for w in sorted(w for w in a if len(w) == dai):
        print(w, len(w))
    if ngan != dai:
        for w in sorted(w for w in a if len(w) == ngan):
            print(w, len(w))
