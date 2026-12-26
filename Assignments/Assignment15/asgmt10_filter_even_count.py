# Write a lambda function using filter () which accepts a list of numbers and returns the count of even numbers.

EvenNumber=lambda n: (n % 2 == 0)

def customFilter(Task, Elements):
    Result=[]

    for no in Elements:
        Ret= Task(no)

        if Ret==True:
            Result.append(no)
    
    return len(Result)

def main():
    nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 12]

    print("Before using filter : ", nums)
    evenNums= customFilter(EvenNumber, nums)
    print("Even numbers count : ", evenNums)

if __name__ == "__main__":
    main()     