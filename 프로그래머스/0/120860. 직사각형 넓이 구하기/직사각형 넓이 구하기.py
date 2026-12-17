def solution(dots):
    x_m = max([dots[i][1] for i in range(len(dots))])
    y_m = max([dots[i][0] for i in range(len(dots))])

    x_n = min([dots[i][1] for i in range(len(dots))])
    y_n = min([dots[i][0] for i in range(len(dots))])

    return (x_m - x_n) * (y_m - y_n)