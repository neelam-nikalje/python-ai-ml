# Write a program which accepts one number and prints its factors.
# Input: 12
# Output: 1 2 3 4 6 12

def main():
    num = int(input("Enter a number: "))
    ans = ""

    for i in range(1, num + 1):
        if num % i == 0:
            if ans == "":
                ans = str(i)
            else:
                ans = ans + " " + str(i)
    print(ans)

if __name__ == "__main__":
    main()    