#Write a program to display Data Type, Memory address and Size in bytes of a variable entered by the user

import sys

a = input("Enter a valaue: ")

print("Data Type:", type(a))
print("Memory Address:", id(a))
print("Size:", sys.getsizeof(a), "bytes")