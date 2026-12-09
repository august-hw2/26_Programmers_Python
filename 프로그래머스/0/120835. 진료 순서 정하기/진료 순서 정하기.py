def solution(emergency):
    arr = sorted(emergency)[::-1]
    return [arr.index(e)+1 for e in emergency] 