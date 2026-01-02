def fibonacci(n):
    first, second = 0, 1
    print(first, second, end=", ")

    for _ in range(2, n):
        next_num = first + second
        print(next_num, end=", ")
        first, second = second, next_num

n = int(input("Enter the number of terms: "))
fibonacci(n)
