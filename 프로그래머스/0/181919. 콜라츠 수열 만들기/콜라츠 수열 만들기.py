def solution(n):
    res = []
    
    while(n != 1):
        res.append(n)
        if n%2: #홀수
            n = 3*n+1
        else:   #짝수
            n //= 2
        
    res.append(1)
    
    return res