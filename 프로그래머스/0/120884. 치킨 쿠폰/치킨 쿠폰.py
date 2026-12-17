def solution(chicken):
    order = chicken
    res = 0
    while(order >= 10):
        res += order // 10
        order = (order // 10) + (order % 10)

    return res