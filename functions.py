# In-built functions
x = int("10")      # converts string to integer
y = float("3.14")  # converts string to float
z = bool(1)        # converts to boolean (1 -> True, 0 -> False)
print("In-Built")
print(x, y, z)     # prints values

# Module functions
import math
print("\n")
print("Module")
print(math.sqrt(4))   # using math.sqrt

# OR import specific function
from math import sqrt
print(sqrt(4))        # directly use sqrt

# List all functions/attributes inside math module
# print(dir(math))


# User Defined Functions
print("\n")
print("User Defined")
def do_sum(first,second):
    print(first + second)
do_sum(1,2)