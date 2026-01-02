def is_armstrong(n):
    num_str=str(n)
    num_digits=len(num_str)
    sum_of_powers=sum(int(digit) ** num_digits for digit in num_str)
    
    return sum_of_powers==n

num=int(input("Enter the number: "))

if is_armstrong(num):
    print(f"{num} is an armstrong number")
else:
    print(f"{num} is not an armstrong number")
    
    
#Function pointer

#paramter function-
#pass by value 
#pass by address
#pass by reference
#with parameter with return 