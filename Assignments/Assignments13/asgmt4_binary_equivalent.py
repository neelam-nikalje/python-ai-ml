# Write a program which accepts one number and prints binary equivalent.

def binaryNum(num):
    binary = ""

    if num == 0:
        binary = "0"

    while num > 0:
        rem = num % 2
        binary = str(rem) + binary
        num = int(num / 2)

    print("Binary equivalent =", binary)

def main():
    num=int(input("Enter a number: "))
    binaryNum(num)

if __name__ == "__main__":
    main() 