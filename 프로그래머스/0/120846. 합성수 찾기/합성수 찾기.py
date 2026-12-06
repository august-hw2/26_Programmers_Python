import math

def solution(n):
    res = 0
    for i in range(4, n+1):
        tmp = []
        for j in range(1, math.isqrt(i) + 1):
            if i%j == 0:
                tmp.append(j)
                tmp.append(i//j)
                
        if len(tmp) >= 3:
            res += 1
        
    return res