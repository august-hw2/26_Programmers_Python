def solution(arr):
    res = []
    for i in arr:
        for j in range(1, i+1):
            res.append(i)
    return res