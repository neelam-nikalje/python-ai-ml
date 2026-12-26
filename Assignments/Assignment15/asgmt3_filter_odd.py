# Write a lambda function using filter () which accepts a list of numbers and returns a list of odd numbers.

OddNumber=lambda n: (n % 2 != 0)

def main():
    nums=[1, 2, 3, 4, 5, 6, 7, 8, 9]

    print("Before using filter : ", nums)
    oddNums= list(filter(OddNumber, nums))
    print("Odd numbers : ", oddNums)

if __name__ == "__main__":
    main()    