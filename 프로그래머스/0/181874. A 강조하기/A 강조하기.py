def solution(myString):
    res = ""
    
    myString = myString.replace('a', 'A')
    
    for i in myString:
        if i != 'A':
            res += i.lower()
        else:
            res += 'A'
            
    return res