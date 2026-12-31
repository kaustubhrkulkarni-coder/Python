#9. Write a program which display first 10 
# even numbers on screen. Output :  4 6 8 10 12 14 16 18 20 

def showEven(No):
    Result = ""
    end = (No * 2)+1
    for i in range(1 ,end, 1):
        if(i%2 == 0):
            Result = Result + str(i) + " "
    return Result



def main():
    num = int(input("Enter the number :- "))
    Result = showEven(num)
    print (Result)
        
    
if __name__ =="__main__":
    main()