#Predict the output:
#Explain the reason.
# Ans:- Error X is not define
#       X define in function and X printing in main body is 2 differnt varible 
#       so before printing x in main body coder programmer have to declert X
#       Example :- X=  23
#                  print(X)

def fun():
    X = 10
    print(X)

fun()
print(X)
