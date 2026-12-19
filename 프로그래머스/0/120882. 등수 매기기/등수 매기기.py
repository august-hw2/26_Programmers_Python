def solution(score):
    s_arr = [sum(i)/2 for i in score]
    s_res = sorted(s_arr, reverse = True)
    
    res = []
    for s in s_arr:
        res.append(s_res.index(s) + 1)
        
    return res