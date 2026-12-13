def solution(arr):
    r = len(arr)    # 행
    c = len(arr[0]) # 열
    
    if r == c:
        return arr
    elif r > c: # 행 > 열
        for i in range(r):
            arr[i] += [0]*(r-c)
    else:       # 행 < 열
        for i in range(c-r):
            arr += [[0]*c]
    return arr