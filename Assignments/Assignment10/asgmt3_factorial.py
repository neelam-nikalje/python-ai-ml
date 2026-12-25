# Write a rpgram which accepts one number and prints factorial of that number
# Input: 5
# Output: 120

num = int(input("Enter a number: "))

fact = 1

for i in range(1, num+1):
    fact=fact*i

print("Factorial is: ", fact)    