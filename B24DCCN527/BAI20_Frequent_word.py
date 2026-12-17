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