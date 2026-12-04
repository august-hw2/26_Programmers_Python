def solution(rsp):
    res = ""
    
    for i in rsp:
        if i == "2":
            res += "0"
        elif i == "5":
            res += "2"
        else:
            res += "5"
    
    return res