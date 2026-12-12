def solution(sides):
    
    res = []
    
    # max(side)가 가장 긴 변일 때
    m = max(sides)
    n = min(sides)
    
    for i in range(m-n+1, m+1):
        res.append(i)

    # side에 없는 수가 가장 긴 변일 때
    for i in range(m+1, n + m):
        res.append(i)
    
    return len(res)