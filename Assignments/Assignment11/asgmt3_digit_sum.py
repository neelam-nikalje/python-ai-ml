# Write a program which accepts one number and prints sum of digits.
# Input: 123
# Output: 6   

def summation(nums):
    sum=0
    for i in nums:
        sum=sum+int(i)
    print(sum)    

def main():
    num=input("Enter a number : ")
    nums = list(num)
    summation(nums)

if __name__ == "__main__":
    main()
