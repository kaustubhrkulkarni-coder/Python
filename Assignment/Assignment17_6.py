#6. Write a program which accept one number and display below pattern. 
# Input : 5
# output
# * * * * *
# * * * *
# * * *
# * *
# *

# 11 12 13 14 15
# 21 22 23 24 25
# 31 32 33 34 35
# 41 42 43 44 45
# 51 52 53 54 55

def main():
    Num1 = int(input("enter number "))
    Num2 = int(input("enter number "))

    for i in range(1, Num1 +1, 1):     
        for j in range(1 , Num2+1, 1):
            if((i + j) > Num1 + 1 ):
                 print(" ",end="")
            else:
                print("* ",end="")
        print("\n")
if __name__ == "__main__":
        main()

