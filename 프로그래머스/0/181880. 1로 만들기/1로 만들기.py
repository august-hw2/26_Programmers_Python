def solution(num_list):
    res = 0
    
    for i in num_list:
        cnt = 0
        while (i != 1):
            if i%2:
                i = (i-1)//2
            else:
                i //= 2
            cnt += 1
        res += cnt
    return res