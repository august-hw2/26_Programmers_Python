def solution(n):
    i = 2
    tmp = []
    
    while i<=n :
        if n%i == 0:
            if i not in tmp:
                tmp.append(i)
            n //= i
        else:
            i += 1
    
    return tmp