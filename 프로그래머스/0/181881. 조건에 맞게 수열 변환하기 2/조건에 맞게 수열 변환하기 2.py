def solution(arr):
    cnt = 0
    while(True):
        new = []
        for i in arr:
            if i>= 50 and not i%2:
                new.append(i//2)
            elif i<50 and i%2:
                new.append(i*2+1)
            else:
                new.append(i)
                
        if arr == new:
            return cnt
        
        cnt += 1
        arr = new