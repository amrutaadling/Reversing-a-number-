def reverse_num (num) : 
    reverse = 0
    while num > 0:
        reverse = reverse*10 + num%10
        num = num//10
        
    return reverse

print(reverse_num(5432))