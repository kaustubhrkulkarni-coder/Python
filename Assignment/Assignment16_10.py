#10. Write a program which accept name from user and 
# display length of its name. Input : Marvellous   Output : 10 

def StrLength(txt):
    Result = len(txt)
    return Result
def main():
    txt = input("Enter the string :- ")
    Result = StrLength(txt)
    print("length of given string is:- ",Result)

if __name__ == "__main__":
    main()