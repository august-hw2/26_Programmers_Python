def solution(num_list):
    res = [0, 0]
    for i in (num_list):
        if i%2: #홀수
            res[1] += 1
        else:   #짝수
            res[0] += 1
            
    return res