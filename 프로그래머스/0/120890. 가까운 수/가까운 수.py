def solution(array, n):
    num = []
    array = sorted(array)
    
    for i in array:
        num.append(abs(i-n))
        
    return array[num.index(min(num))]