def solution(my_string, m, c):
    arr = list(my_string)
    res = ""
    for i in range(c-1, len(arr), m):
        res += arr[i]
    return res
        