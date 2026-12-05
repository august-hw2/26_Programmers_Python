def solution(my_string):
    res = []
    
    for i in my_string:
        if i.isnumeric():
            res.append(int(i))
    
    return sorted(res)