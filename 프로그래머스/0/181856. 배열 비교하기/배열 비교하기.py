def solution(arr1, arr2):
    x = len(arr1)
    y = len(arr2)
    s_x = sum(arr1)
    s_y = sum(arr2)
    
    if x > y:
        return 1
    elif x < y:
        return -1
    elif x == y:
        if s_x > s_y:
            return 1
        elif s_x < s_y:
            return -1
        else:
            return 0