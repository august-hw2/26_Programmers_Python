def solution(arr, k):
    
    res = []
    
    for i in range(len(arr)):
        if arr[i] not in res:
            res.append(arr[i])
    
    if len(res) < k:
        res.extend([-1]*(k-len(res)))
    
    return res[0:k]