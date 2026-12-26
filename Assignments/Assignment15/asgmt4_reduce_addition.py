# Write a lambda function using reduce () which accepts a list of numbers and returns the addition of all elements.

Addition = lambda A, B: A+B   

def customReduce (Task, Elements):
    Ret=0
    
    for no in Elements:
        Ret=Task(Ret, no)

    return Ret

def main():
    nums=[1, 2, 3, 4, 5]
    
    print("Before using reduce : ", nums)
    sum= customReduce (Addition, nums)
    print("Addition : ", sum)

if __name__ == "__main__":
    main()    