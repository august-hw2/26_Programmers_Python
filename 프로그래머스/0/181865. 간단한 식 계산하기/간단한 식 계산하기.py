def solution(binomial):
    cal = binomial.split()
    cal[0], cal[2] = int(cal[0]), int(cal[2])
    
    if cal[1] == '+':
        return cal[0] + cal[2]
        
    elif cal[1] == '-':
        return cal[0] - cal[2]
        
    elif cal[1] == '*':
        return cal[0] * cal[2]