#day7
# what is function:
#a function is a block of code that runs only when it is called.
#why use function:
#1. avoid repetition of code.
#2. make program clean & organized.
#easy to debug and reuse code.

#syntax:
#def function_name():
#    # code

#example:
def greet():
    print("Hello, welcome!")
#function call:
greet()
#output: Hello, welcome!

#function with parameters:
#use to pass valuses.
#syntax:
#def function_name(parameters):
#    # code
#example:
def greet(name):
    print(f"Hello, {name}! Welcome!")
#function call with argument:
greet("kashish")
#give more than one argument:
greet("vishu")
greet("sakii")
#output: Hello, kashish! Welcome!

#default parameter:
def greet2(name="Guest"):
    print(f"Hello, {name}! Welcome!")
#function call with default parameter:
greet2()

#default parameter:
def greet3(name="Guest"):
    print(f"Hello, {name}! Welcome!")
#function call with default parameter but priority to argument:
greet3("kashish")

#function with return statement:
#use when we want to send a result back.
#example:
def add(a,b):
    return a+b
#function call with return value:
print( f"Result: {add(5,3)}")    

#------------------------------------------------------------------------------------------------

#Task 1:
#create a function to calculater and return result.

def calculate(a,b):
    return a+b, a-b, a*b, a/b
result = calculate(10,20)
print(f"Result: {result}")

#Task 2:
#create a function to check if a number is even or odd with user input.
def check_even_odd(num):
    if num%2==0:
        return "Even"
    else:
        return "Odd"

num = int(input("Enter a number: "))
print(f"check even odd: {num} ", check_even_odd(num))

#task 3:
#create a function to find the factorial of a number with user input.
#output: Factorial of 5!= 5*4*3*2*1 is: 120
def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    return fact
num = int(input("Enter a number: "))
print(f"Factorial of {num}! is: {factorial(num)}")
#output: Factorial of 5! is: 120

#second method:
def factorial2(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial2(n-1)
num = int(input("Enter a number: "))
print(f"Factorial of {num}! is: {factorial2(num)}")


#task 4:
#create a function to check thye maximum of three numbers with user input.
def max_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c    
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
print(f"Maximum of three numbers: {max_of_three(a,b,c)}")

# #task 5:
# #create a function to check if a string is palindrome or not with user input.
def is_palindrome(s):
     if s == s[::-1]: #check if string is equal to its reverse
        return "the text is a palindrome"
     else:
        return "not a palindrome"  
text = input("Enter a string: ")
result = is_palindrome(text)
print(f"{text} {result}")

#second method:
def is_palindrome2(s):
    s = s.replace(" ", "").lower() #convert string to lowercase and remove spaces
    return s == s[::-1]: #check if string is equal to its reverse
text = input("Enter a string: ")
result = is_palindrome2(text)
if result:
    print(f"{text} is a palindrome")
else:    print(f"{text} is not a palindrome")


#Task 6:
#create a  function to find area of circle with user input.
def area_of_circle(r):
    pi = 3.14
    area = pi * r ** 2
    return area
r = float(input("Enter the radius of the circle: "))
print(f"Area of the circle with radius {r} is: {area_of_circle(r)}")

#second method:
def area_of_circle2(r):
    import math
    area = math.pi * r ** 2
    return area
r = float(input("Enter the radius of the circle: "))
print(f"Area of the circle with radius {r} is: {area_of_circle2(r)}")