#1. Write a program which accepts length and width of rectangle and prints area.
def Area(Le,wi):
    area = Le * wi
    return area


def main():
    length = int(input("enter length :-> "))
    width = int(input("enter width :-> "))

    area = Area(length,width)

    print("Area of rectangel is",area)

if __name__ == "__main__":
    main()