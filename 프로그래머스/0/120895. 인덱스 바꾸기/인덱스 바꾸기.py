def solution(my_string, num1, num2):
    res = list(my_string)
    tmp = res[num1]
    res[num1] = res[num2]
    res[num2] = tmp
    
    return ''.join(res)