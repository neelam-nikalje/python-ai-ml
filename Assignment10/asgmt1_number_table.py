# Write a program which accepts one number and prints muliplication table of that number
# Input: 4
# Output: 4, 8, 12, 16, 20, 24, 28, 32, 36, 40

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, " X ", i, " = ", num*i)