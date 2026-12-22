# 4Write a program which accepts one number
# and prints that many numbers starting from 1

def main():
    Num = int(input("Enter number :-> "))
    size = Num
    for i in range(size,0,-1):
        print(i, end=" ")

if __name__ == "__main__":
    main()