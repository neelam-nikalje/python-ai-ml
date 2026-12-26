# Write a lambda function which accepts two numbers and returns maximum number.

maxNumber= lambda N1,N2 :  N1 if N1 > N2 else N2

def main():
    num1=int(input("Enter first number : "))
    num2=int(input("Enter second number : "))
    result=maxNumber(num1, num2)
    print("Maximum number : ", result)

if __name__ == "__main__":
    main()    
