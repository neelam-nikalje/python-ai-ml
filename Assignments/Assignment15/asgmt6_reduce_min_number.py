# Write a lambda function using reduce () which accepts a list of numbers and returns the minimum element.

MinNumber = lambda A, B: A if A < B else B

def customReduce (Task, Elements):
    Ret=Elements[0]
    
    for no in Elements:
        Ret=Task(Ret, no)

    return Ret

def main():
    nums=[1, 2, 3, 4, 5]
    
    print("Before using reduce : ", nums)
    sum= customReduce (MinNumber, nums)
    print("Minimum Element : ", sum)

if __name__ == "__main__":
    main()    