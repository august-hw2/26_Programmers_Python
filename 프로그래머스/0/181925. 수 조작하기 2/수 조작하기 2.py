def solution(numLog):
    res = ""
    
    for i in range(1, len(numLog)):
        tmp = numLog[i] - numLog[i-1]
        if tmp == 1:
            res += "w"
        elif tmp == -1:
            res += "s"
        elif tmp == 10:
            res += "d"
        elif tmp == -10:
            res += "a"
            
    return res