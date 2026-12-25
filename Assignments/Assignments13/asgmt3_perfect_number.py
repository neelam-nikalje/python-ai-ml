# Write a program which accepts one number and checks whether it is perfect number or not.
# Input: 6
# Output: Perfect Number

def perfectNumber(n):
    sum=0
    
    for i in range(1, n):
        if n % i == 0:
            sum = sum + i

    if sum == n:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


def main():
    num=int(input("Enter a number: "))
    perfectNumber(num)

if __name__ == "__main__":
    main()    