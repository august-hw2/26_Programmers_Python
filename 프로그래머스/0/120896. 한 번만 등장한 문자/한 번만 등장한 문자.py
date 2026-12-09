def solution(s):
    res = []
    
    for i in s:
        if s.count(i) == 1:
            res.append(i)
    
    return ''.join(sorted(res))