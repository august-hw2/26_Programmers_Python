def solution(my_string, num1, num2):
    res = list(my_string)
    res[num1], res[num2] = res[num2], res[num1]
    return ''.join(res)