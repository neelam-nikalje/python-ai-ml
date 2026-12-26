# Write a lambda function using reduce () which accepts a list of numbers and returns the product of all elements.

Multiply = lambda A, B: A*B   

def customReduce (Task, Elements):
    Ret=Elements[0]
    
    for no in Elements:
        Ret=Task(Ret, no)

    return Ret

def main():
    nums=[1, 2, 3, 4, 5]
    
    print("Before using reduce : ", nums)
    ans= customReduce (Multiply, nums)
    print("Mutlitplication : ", ans)

if __name__ == "__main__":
    main()    