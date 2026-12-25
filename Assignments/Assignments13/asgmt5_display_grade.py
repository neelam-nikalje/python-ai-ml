# Write a program which accepts marks and displays grade.
# Condition Example:
# . ≥75 Distinction
# . ≥60->First Class
# . ≥ 50-Second Class
# . < 50-Fail

def displaysGrade(marks):
    if marks >= 75:
        print("Distinction")

    elif marks >= 60:
        print("First Class")

    elif marks >= 50:
        print("Second Class")

    else:
        print("Fail")


def main():
    marks=int(input("Enter a number: "))
    displaysGrade(marks)

if __name__ == "__main__":
    main() 