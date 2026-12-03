def solution(num_list):
    odd = int(''.join(str(i) for i in num_list if i%2))
    even = int(''.join(str(i) for i in num_list if i%2==0))
    return odd+even