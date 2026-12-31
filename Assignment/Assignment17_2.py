#2. Write a program which accept one number and display below pattern. 
# Input : 5  Output :
# * * * * *
# * * * * *
# * * * * *
# * * * * *
# * * * * *

def main():
    row = int(input("Enter no of rows :- "))
    col = int(input("Enter no of coloums :- "))

    for i in range(0,row,1):
        for j in range(0 ,col, 1):
            print("* ",end="")
        print("\n")
if __name__ == "__main__":
    main()