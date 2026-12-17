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
