def solution(my_string):
    res = [0]*52
    
    for s in my_string:
        if s.isupper():
            i = ord(s) - 65
        else:
            i = ord(s) - 97 + 26
        res[i] += 1
            
    return res