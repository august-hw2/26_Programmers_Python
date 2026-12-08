import math

def solution(arr):
    l = len(arr)
    
    if l & (l-1) == 0:
        return arr
    
    arr.extend([0]*(2**int(math.log2(l)+1)-l))
    
    return arr