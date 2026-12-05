def solution(order):
    s = str(order)
    num = frozenset({'3', '6', '9'})
    res = 0
    for i in s:
        if i in num:
            res += 1
            
    return res