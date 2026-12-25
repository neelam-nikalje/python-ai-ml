# Write a program which accepts one character and checks whether it is vowel or consonant.
# Input: a
# Output: Vowel

def main(): 
    text= input("Enter a character : ")
    vowels=['a', 'e', 'i', 'o', 'u']   
    
    for i in vowels:
        if(text == i):
            print("Vowel")
            break
    else:
        print("Consonant")

if __name__ == "__main__":
    main()