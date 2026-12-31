# 5.Write a program which display 10 to 1 on screen.
# Output : 10  9 8 7 6 5 4 3 2 1
def reverse(Num):
    result = " "
    for i in range(Num-1, 0, -1):
        result = result + str(i) + " "
    return result

def main():
    size = int(input("Enter number :- "))
    result = reverse(size)
    print(result)

if __name__ == "__main__":
    main()