# Write a lambda function using filter () which accepts a list of strings and returns a list of strings having length greater than 5.

maxLength = lambda str: len(str) > 5 

def customFilter(Task, Elements):
    Result=[]

    for no in Elements:
        Ret= Task(no)

        if Ret==True:
            Result.append(no)
    
    return Result

def main():
    animals=["Lion", "Tiger", "Giraffe", "Zebra", "Elephant", "Monkey", "Deer"]
    
    print("Before using filter : ", animals)
    result= customFilter(maxLength, animals)
    print("Strings length greater than 5 : ", result)

if __name__ == "__main__":
    main()    