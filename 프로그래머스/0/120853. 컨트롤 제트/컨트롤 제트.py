def solution(s):
    arr = s.split()
    res = 0
    for i, a in enumerate(arr):
        if a == "Z":
            res -= int(arr[i-1])
        else:
            res += int(a)
    return res
        