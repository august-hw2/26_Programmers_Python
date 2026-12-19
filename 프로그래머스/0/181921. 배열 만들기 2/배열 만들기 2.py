def solution(l, r):
    res = []
    
    for i in range(l, r + 1):
        if not set(str(i)) - set(['0', '5']):
            res.append(i)
            
    return res if res else [-1]