# Write a program to display
# Data type
# memory address
# size in bytes of a variable entered by the user.

# Take input from the user
x=input("Enter a value: ")

# Display data type
print("Data Type: ", type(x))

# Display memory address
print("Memery Address: ", id(x))

# Display size in bytes
import sys
print("Size in bytes:", sys.getsizeof(x))