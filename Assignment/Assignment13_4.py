# 4 Write a program which accepts one number and prints binary equivalent. 
def binary(iValue):
        biDigit = 0
        result = ""
      
        while(iValue > 0):
            biDigit = iValue % 2
            result = str(biDigit) + result
            iValue = iValue // 2
    
        return result

def main():
    Num = int(input("Enter Number :-> "))
    Ret = 0
    Ret = binary(Num)
    print(Ret)

   

if __name__ == "__main__":
    main()