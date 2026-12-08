def solution(a, d, included):
    res = 0
    for i, b in enumerate(included):
        if b:
            res = res + a + i*d

    return res