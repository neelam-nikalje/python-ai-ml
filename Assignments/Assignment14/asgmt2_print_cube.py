# Write a lambda function which accepts one number and returns cube of that number.

cubeNumber = lambda n : n**3

def main():
    num = int(input("Enter a number : "))
    result=cubeNumber(num)
    print("Cube of number : ",result)

if __name__ == "__main__":
    main()    