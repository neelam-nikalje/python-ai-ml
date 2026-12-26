# Write a lambda function which accepts one number and returns square of that number.

squareNumber = lambda n: n**2

def main():
    num = int(input("Enter a number : "))
    result=squareNumber(num)
    print("Square of number : ", result)

if __name__ == "__main__":
    main()  