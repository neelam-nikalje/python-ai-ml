# Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def addition(n1, n2):
    print("Addition : ", n1+n2)

def subtraction(n1, n2):
    print("Subtraction : ", n1-n2)

def multiplication(n1, n2):
    print("Multiplication : ", n1*n2)

def division(n1, n2):
    print("Division : ", n1/n2)

def main():
    num1=int(input("Enter first number : "))    
    num2=int(input("Enter second number : ")) 

    addition(num1, num2)
    subtraction(num1, num2)
    multiplication(num1, num2)
    division(num1, num2)

if __name__ == "__main__":
    main()
