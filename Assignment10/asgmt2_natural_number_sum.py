# Write a program which accptes one number and prints sum of first N natural numbers
# Input: 5
# Output: 15

N = int(input("Enter a number: "))

total = 0
for i in range(1, N + 1):
    total += i

print("Sum: ", total)    
