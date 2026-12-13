def solution(picture, k):
    answer = []

    for x in range(len(picture)):
        tmp = []
        for y in range(len(picture[x])):
            tmp.append(picture[x][y]*k)
        for z in range(k):
            answer.append(''.join(tmp))

    return answer