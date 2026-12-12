def solution(n):
    i = 2
    tmp = []
    
    while i<=n :
        if n%i == 0:
            tmp.append(i)
            n //= i
        else:
            i += 1
            
    res = list(set(tmp))
    
    return sorted(res)