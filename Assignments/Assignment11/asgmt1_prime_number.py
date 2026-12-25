# Write a program which accepts one number and checks whether it is prime or not.
# Input: 11
# Output: Prime Number

def isPrime(n):
    if n<=1:
        return "Neither prime nor composite"
    
    for i in range(2, n):
        if n%i==0:
            return "Composite number"

    return "Prime Number"            

def main():
    num=int(input("Enter a number : "))
    result = isPrime(num)
    print(result)

if __name__ == "__main__":
    main()  