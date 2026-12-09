def solution(i, j, k):
    res = 0
    
    for a in range(i, j+1):
        if str(k) in str(a):
            res += str(a).count(str(k))
    
    return res