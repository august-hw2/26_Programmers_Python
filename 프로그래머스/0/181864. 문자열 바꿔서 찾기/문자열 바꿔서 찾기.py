def solution(myString, pat):
    res = ""
    for s in myString:
        if s == 'A':
            res += 'B'
        elif s == 'B':
            res += 'A'
        
    if pat in res:
        return 1
    else:
        return 0