#7.  Write a program which accept one number and display below pattern. 

# 1 2 3 4 5
# 1 2 3 4 5
# 1 2 3 4 5
# 1 2 3 4 5
# 1 2 3 4 5

def main():
    num = int(input("enter number"))
    for i in range(1,num+1,1):
        for j in range(1, num + 1,1):
            print(j,end=" ")
        print("\n")



if __name__ == "__main__":
    main()

