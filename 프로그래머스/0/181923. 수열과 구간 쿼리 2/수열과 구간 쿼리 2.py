def solution(arr, queries):
    res = []
    
    for s, e, k in queries:
        tmp = []
        for i in range(s, e+1):
            if arr[i] > k:
                tmp.append(arr[i])
        if tmp:
            res.append(min(tmp))
        else:
            res.append(-1)
    return res