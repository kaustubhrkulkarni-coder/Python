#6. Write a program to display: -> Data type, Memory address, Size in bytes
# of a variable entered by the user.

from sys import getsizeof

x = 10

print(type(x))
print(id(x))
print(getsizeof(x))