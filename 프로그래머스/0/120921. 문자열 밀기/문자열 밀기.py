def solution(A, B):
    
    a, b = list(A), list(B)
    
    for i in range(len(A)):
        if a == b:
            return i
        
        a.insert(0, a.pop())
        
    return -1