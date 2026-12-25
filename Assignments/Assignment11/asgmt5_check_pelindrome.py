# Write a program which accepts one number and checks whether it is palindrome or not.
# Input: 121
# Output: Palindrome

def palindromeNumber(num):
    temp = num
    rev = 0

    while num > 0:
        digit = num % 10 #Extracts the last digit.
        rev = rev * 10 + digit #Builds the reversed number
        num = int(num / 10) #Removes the last digit from decimal point 12.1 = 12.

    if temp == rev:
        print("Palindrome")
    else:
        print("Not a Palindrome")


def main():
    num = int(input("Enter a number: "))
    palindromeNumber(num)

if __name__ == "__main__":
    main()