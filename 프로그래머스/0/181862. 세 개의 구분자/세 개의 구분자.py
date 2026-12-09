import re

def solution(myStr):
    res = [i for i in re.split(r"[a-c]", myStr) if i]
    return res if res else ["EMPTY"]