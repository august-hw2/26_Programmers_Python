def solution(arr):
    for idx, a in enumerate(arr):
        if a >= 50 and a%2 == 0:
            arr[idx] //= 2
        elif a < 50 and a%2 == 1:
            arr[idx] *= 2
    return arr