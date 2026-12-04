def solution(rny_string):
    res = ""
    for i in rny_string:
        if i == 'm':
            res += "rn"
        else:
            res += i
    return res