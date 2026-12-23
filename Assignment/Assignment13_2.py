#2 Write a program which accepts radius of circle and prints area of circle.

def Area(pi,radius):
    area = pi * (radius * radius)
    return area


def main():
    pi = 3.14
    radius = int(input("enter radius :-> "))

    area = Area(pi,radius)

    print("Area of circle is",area)

if __name__ == "__main__":
    main()