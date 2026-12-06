def solution(age):
    res = [int(i) for i in str(age)]
    
    return ''.join(chr(97+i) for i in res)
    