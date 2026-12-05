def solution(arr, intervals):
    res = []
    for i in intervals:
        a, b = i
        res += arr[a:b+1]
    return res