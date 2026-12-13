def solution(keyinput, board):
    res = [0, 0]
    lr = board[0]//2
    ud = board[1]//2
    
    for i in keyinput:
        if i == "up" and res[1]+1 <= ud:
            res[1] += 1
        elif i == "down" and res[1]-1 >= -ud:
            res[1] -= 1
        elif i == "left" and res[0]-1 >= -lr:
            res[0] -= 1
        elif i == "right"  and res[0]+1 <= lr:
            res[0] += 1
            
    return res