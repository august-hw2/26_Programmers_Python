def solution(strArr):
    res = []
    for i in strArr:
        if "ad" not in i:
            res.append(i)
    return res