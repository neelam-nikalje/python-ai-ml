# Write a program which accepts one number and prints reverse of that number.
# Input: 123
# Output: 321

def reverseNumber(num):
    rev = ""
    for i in range(len(num)-1, -1, -1):
        rev = rev + num[i]
    print(rev)

def main():
    num=input("Enter a number : ")
    reverseNumber(num)

if __name__ == "__main__":
    main()    