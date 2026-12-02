def solution(n):
    res = []
    
    for i in range(1, int(n**0.5) + 1):
        if n%i == 0:
            res.append(i)
            res.append(n//i)
    
    return sorted(set(res))