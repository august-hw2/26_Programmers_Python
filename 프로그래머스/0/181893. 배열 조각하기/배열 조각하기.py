def solution(arr, query):

    for i, q in enumerate(query):
        if i%2: #홀수
            arr = arr[q:]
        else:   #짝수
            arr = arr[:q+1]
    
    return arr