# Write a program which accepts one number and checks whether its divisible by 3 and 5
# Input : 15
# Output: Divisible by 3 and 5
num = int(input("Enter a number: "))

if(num % 3 == 0 and num % 5 == 0):
    print("Divisible by 3 and 5")
elif(num % 3 == 0):
    print("Divisible by 3")
elif(num % 5 == 0):
    print("Divisible 5")   
else:
    print("Not divisible by 3 and 5")     