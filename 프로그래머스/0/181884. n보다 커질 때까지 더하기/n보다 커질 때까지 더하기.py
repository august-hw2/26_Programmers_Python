def solution(numbers, n):
    for i in range(len(numbers)+1): #인덱스로 사용하므로 +1 해줘야 함
        if sum(numbers[:i]) > n:
            return sum(numbers[:i])