def solution(num, k):
    s_num = list(str(num))
    s_k = str(k)
    
    if s_k in frozenset(s_num):
        return s_num.index(s_k)+1
    else:
        return -1