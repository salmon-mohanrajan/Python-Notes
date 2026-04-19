#Global Variables

# Variables that are created outside of a function are known as global variables.

#Example
# Create a variable outside of a function, and use it inside the function
x = "awesome"
def myfunc():
    print("Python is " + x)
myfunc()

# Global variables can be used by everyone, both inside nad outside of the function.

# If you create a variable with the same name inside a function, this variable will be local, and can only be used inside the function. 
# The global variable with the same name will remain as it was, 
# global and with the original value.

#Example
#Create a variable inside a function, with the same name as the global variable

x = "awesome" #this is global variable, it can be used again
def myfunc():
    x = "fantastic" #this is local variable, it can be used only inside the function
    print("Python is " + x)
myfunc() #here it shows local variable as output

print("Python is " + x) #here it shows global variable as output