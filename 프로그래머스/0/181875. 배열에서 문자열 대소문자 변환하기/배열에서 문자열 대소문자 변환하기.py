def solution(strArr):
    for idx, s in enumerate(strArr):
        if idx%2: #홀수
            strArr[idx] = s.upper()
        else:   #짝수
            strArr[idx] = s.lower()
    return strArr