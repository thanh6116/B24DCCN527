a = []
for i in range(int(input())): a.append(input())
while len(a)>0:
    ind = len(a)
    for i in range(len(a)):
        if a[i]=='':
            ind = i
            break
    print(f'{a[0]}: {ind-1}')
    a = a[ind+1:]

# Mã hóa ceasar
# def caesar_cipher(s: str, k: int) -> str:
#     shift = k % 26
#     res = []

#     for ch in s:
#         if 'A' <= ch <= 'Z':
#             base = ord('A')
#             res.append(chr((ord(ch) - base + shift) % 26 + base))
#         elif 'a' <= ch <= 'z':
#             base = ord('a')
#             res.append(chr((ord(ch) - base + shift) % 26 + base))
#         else:
#             res.append(ch)

#     return "".join(res)


# if __name__ == "__main__":
#     t = int(input().strip())
#     for _ in range(t):
#         parts = input().strip().split()
#         s = parts[0]
#         k = int(parts[1])
#         print(caesar_cipher(s, k))

# tách chuỗi lặp và không lặp
# from math import *

# t = int(input())
# for _ in range(t):
#     s = input().strip()
#     res = []
#     ans = []

#     for c in set(s):
#         x = s.count(c)
#         if x == 1:
#             res.append(c)
#         else:
#             ans.append(c)
#     res.sort()
#     ans.sort()

    

#     print("".join(res) if res else "NONE") 
#     print("".join(ans) if ans else "NONE")