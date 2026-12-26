# Write a lambda function which accepts two numbers and returns minimum number.

minimumNumber= lambda n1, n2: n1 if n1 < n2 else n2

def main():
    num1=int(input("Enter first number : "))
    num2=int(input("Enter second number : "))
    result=minimumNumber(num1, num2)

    print("Minimum number : ", result)

if __name__ == "__main__":
    main()