def solution(arr, n):
    if len(arr)%2: #홀수
        for i in range(0, len(arr)+1, 2):
            arr[i] += n
    else:   #짝수
        for i in range(1, len(arr), 2):
            arr[i] += n
        
    return arr