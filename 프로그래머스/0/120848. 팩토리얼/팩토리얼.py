def solution(n):
    tmp = 1
    res = 1
    while(res <= n):
        tmp += 1
        res *= tmp
        
    return tmp-1