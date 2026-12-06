def solution(my_strings, parts):
    res = ""
    for p in range(len(parts)):
        i = my_strings[p]
        x, y = parts[p]
        res += i[x:y+1]
    return res