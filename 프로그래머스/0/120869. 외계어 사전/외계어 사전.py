def solution(spell, dic):
    s = sorted(''.join(spell))
    for d in dic:
        if s == sorted(d):
            return 1
    return 2