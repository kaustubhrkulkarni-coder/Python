# 5. What is the difference between: print() And return Explain with function example.

# Ans :- print() is Display value on screen as out put to end user
#        return sends value back to caller, return value can be store and reuse it

#********** Return value *************
def digit(iVal):
    x = 0
    x = 10 + 1
    return x

Num = 0
iNo = 0
Num = digit(iNo)
print(Num)

#***************** Print value did not return anything *************
def Display():
    print("Good Morning")

Display()