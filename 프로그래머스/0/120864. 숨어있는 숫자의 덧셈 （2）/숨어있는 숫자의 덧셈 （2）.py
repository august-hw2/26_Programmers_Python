import re

def solution(my_string):
    num = re.split(r"[a-z|A-Z]", my_string)

    return sum(int(i) for i in num if i != '')