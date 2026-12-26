# Write a lambda function using filter () which accepts a list of numbers and returns a list of even numbers.

EvenNumber=lambda n: (n % 2 == 0)

def main():
    nums=[1, 2, 3, 4, 5, 6, 7, 8, 9]

    print("Before using filter : ", nums)
    evenNums= list(filter(EvenNumber, nums))
    print("Even numbers : ", evenNums)

if __name__ == "__main__":
    main()     