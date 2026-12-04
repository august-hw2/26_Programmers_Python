def solution(n):
    if n%2: #홀수
        return sum(i for i in range(1, n+1, 2))
    else:   #짝수
        return sum(i**2 for i in range(2, n+2, 2))