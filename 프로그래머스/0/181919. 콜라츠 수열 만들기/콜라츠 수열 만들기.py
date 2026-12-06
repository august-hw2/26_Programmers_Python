def solution(n):
    res = [n]
    
    while(n != 1):
        if n%2: #홀수
            n = 3*n+1
        else:   #짝수
            n //= 2
        res.append(n)
        
    return res