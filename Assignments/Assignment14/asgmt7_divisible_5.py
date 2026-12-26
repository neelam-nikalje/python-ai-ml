# Write a lambda function which accepts one number and returns True if divisible by 5.

divisible = lambda n : n % 5 == 0

def main():
    num=int(input("Enter a number : "))
    result=divisible(num)

    print("Number divisible by 5 : ", result)

if __name__=="__main__":
    main()    