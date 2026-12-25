# Write a program which accepts one number and prints that many numbers in reverse order.
# Input: 5
# Output: 5 4 3 2 1

def reverseNumber(num):
    rev = ""
    for i in range(num, 0, -1):
        rev = rev + str(i)

    print(rev)

def main():
    num=int(input("Enter a number : "))
    reverseNumber(num)

if __name__ == "__main__":
    main()    