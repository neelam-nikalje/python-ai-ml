# Write a program which accepts radius of circle and prints area of circle.

def circleArea(r):
    area= 3.14 * r * r
    print("Area of Circle : ",area)


def main():
    radius=int(input("Enter radius of circle : "))
    circleArea(radius)

if __name__ == "__main__":
    main()    