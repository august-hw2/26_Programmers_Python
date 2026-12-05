def solution(order):
    s = str(order)
    res = 0
    for i in s:
        if i == "3" or i == "6" or i == "9":
            res += 1
            
    return res