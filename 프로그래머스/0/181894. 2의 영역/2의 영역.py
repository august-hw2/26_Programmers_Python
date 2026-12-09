def solution(arr):
    res = [i for i, x in enumerate(arr) if x == 2]
    
    if not res:
        return [-1]
    
    return arr[res[0]:res[-1]+1]