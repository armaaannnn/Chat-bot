arr = [10, 20, 30, 40, 50]
print(arr)  # Output: [10, 20, 30, 40, 50]

print(arr[0])   # First element → 10
print(arr[-1])  # Last element → 50

arr[1] = 25
print(arr)  # Output: [10, 25, 30, 40, 50]

arr.append(60)
print(arr)  # Output: [10, 25, 30, 40, 50, 60]

arr.insert(2, 35)  # Insert 35 at index 2
print(arr)  # Output: [10, 25, 35, 30, 40, 50, 60]

arr.remove(30)  
print(arr)  # Output: [10, 25, 35, 40, 50, 60]

arr.pop(3)  # Removes element at index 3 (40)
print(arr)  # Output: [10, 25, 35, 50, 60]

del arr[1]  # Removes element at index 1 (25)
print(arr)  # Output: [10, 35, 50, 60]

# del arr  # Deletes entire array

print(len(arr))  # Output: 4

#Iterating through array
for num in arr:
    print(num, end=" ")  # Output: 10 35 50 60

i = 0
while i < len(arr):
    print(arr[i], end=" ")  # Output: 10 35 50 60
    i += 1

arr.sort()  # Sorts in ascending order
print(arr)  # Output: [10, 35, 50, 60]

arr.sort(reverse=True)  # Sorts in descending order
print(arr)  # Output: [60, 50, 35, 10]

if 50 in arr:
    print("50 is in the array")  # Output: 50 is in the array

index = arr.index(50)  # Finds the index of 50
print(index)  # Output: 1

new_arr = arr.copy()
print(new_arr)  # Output: [60, 50, 35, 10]
