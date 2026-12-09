def solution(array):
    res = 0
    for i in array:
        res += str(i).count('7')
    return res