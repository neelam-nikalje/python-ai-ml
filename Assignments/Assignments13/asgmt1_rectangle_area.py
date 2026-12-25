# Write a program which accepts length and width of rectangle and prints area.

def rectangleArea(l, w):
    print("Area of Rectangle : ",l*w)


def main():
    lenght=int(input("Enter a lenght : "))
    width=int(input("Enter a width : "))
    rectangleArea(lenght, width)

if __name__ == "__main__":
    main()    