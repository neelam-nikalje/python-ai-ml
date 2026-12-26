# Write a lambda function using filter () which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

divisible = lambda n: n % 5 == 0 and n % 3 ==0 

def customFilter(Task, Elements):
    Result=[]

    for no in Elements:
        Ret= Task(no)

        if Ret==True:
            Result.append(no)
    
    return Result

def main():
    nums=[15, 22, 30, 41, 45, 53, 60, 74, 75, 89]
    
    print("Before using reduce : ", nums)
    result= customFilter(divisible, nums)
    print("List of numbers divisible by 3 & 5 : ", result)

if __name__ == "__main__":
    main()    