def is_perfect(n):
    
    sum_of_divisor=0
    
    for i in range(1,n//2+1):
        if n % 1==0:
            sum_of_divisor=sum_of_divisor + i
            
    return sum_of_divisor == n
 
num = int(input("Enter the number: "))

if is_perfect(num):
    print(f"{num} is a perfect number")
else:
    print(f"{num} is not a perfect number")