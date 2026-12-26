# Write a lambda function which accepts three numbers and returns largest number.

multiply=lambda N1, N2, N3: N1 if N1 > N2 and N1 > N3 else N2 if N2 > N1 and N2 > N3 else N3

def main():
    num1=int(input("Enter first number : "))
    num2=int(input("Enter second number : "))
    num3=int(input("Enter third number : "))
    result=multiply(num1, num2, num3)

    print("Largest Number : ", result)

if __name__ == "__main__":
    main()    