# Write a lambda function using map () which accepts a list of numbers and returns a list of squares of each number.

Square = lambda n:  n**2 

def main():
    nums=[1, 2, 3, 4, 5]

    print("Before using map : ", nums)
    squares= list(map(Square, nums))
    print("Square of numbers : ", squares)

if __name__ == "__main__":
    main()    