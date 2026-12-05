def solution(array, n):
    res = 0
    for i in array:
        if n == i:
            res += 1
    return res