def tao_tap(s):
    ket_qua = set()             
    s_thuong = s.lower()        
    
    for c in s_thuong:          
        
        if not c.isspace() and c not in '.,?':
            ket_qua.add(c)   
            
    return ket_qua

a = tao_tap(input())
b = tao_tap(input())
if not (a | b):
    print('1.00')
else:
    print(f'{len(a & b) / len(a | b):.2f}')



# t = int(input())

# for _ in range(t):
#     vec1 = list(map(int, input().split()))
#     vec2 = list(map(int, input().split()))
    
#     if len(vec1) != len(vec2):
#         print("INVALID")
#     else:
#         set1 = set(vec1)
#         set2 = set(vec2)
        
#         giao = len(set1 & set2)
#         hop = len(set1 | set2)
        
#         if hop == 0:
#             print("0.00000")
#         else:
#             print(f"{giao / hop:.5f}")