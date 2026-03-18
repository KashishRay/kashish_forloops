# #what is loops in python?
# #Loops is a use to  repeated execution of a block of code. until the condition is met. 
# #types of loops in python:
# #1. for loop
# #2. while loop


# #1. for loops :
# # is use when we know the how many time we repeat the code.
# #syntax:
# #for variable in sequence:
# #    # block of code to be executed
# #range() function is commonly used in for loops to generate a sequence of numbers. For example, to print the numbers from 0 to 4, we can use the following code:
# # ranges come with three parameters:
# #  1. start
# #  2. stop
# #  3. step.
# for i in range(1,6):
#     print(i)
#     #output:
#     #1,2,3,4,5
  
# #keypoints:
# #range (start,stop )genterate numbers .
# #loop run fix number of times.

# #2 . While loops:
# # while repeats until the condition is false.
# #syntax:
# #while condition:
# #    # block of code to be executed
# #example:
# i=1
# while i<=5:
#     print(i)
#     i+=1
#     #output:
#     #1,2,3,4,5
    
# #keypoints:

# #loop control statement:

# #1. break:
# #stop the loop immediately. 
# #example:
# for i in range(1,6):
#     if i == 3:
#         break
#     print(i)
#     #output:
#     #1,2

# #2. continue:
# #skip the current iteration .
# #example:
# for i in range(1,6):
#     if i == 3:
#         continue
#     print(i)
#     #output:
#     #1,2,4,5

# #3. pass:
# #Dose nothing. it is used as a (placeholder).
# #example:
# for i in range(1,6):
#     if i == 3:
#         pass
#     print(i)
#     #output:
#     #1,2,3,4,5

#-----------------------------------------------------------------------------------------

# #Task 1:
# #print number from 1 to 10 using for loop.
# for i in range(1,11):
#     print(f"for loop 1 to 10: {i}")
# #output:
# #1,2,3,4,5,6,7,8,9,10

# #Task 2:
# #print the even number from 1 to 20 using for loop and.

# for i in range(1,21):
#     if i%2==0:
#         print(f"Even number from 1 to 20: {i}")
# #second method:
# for i in range(2,21,2):
#     print(f"Even number from 1 to 20: {i}")
# #output:
# #2,4,6,8,10,12,14,16,18,20
# use for decending order:
# for i in range(21,1,-1):
#     print(f"Even number from 20 to 2: {i}")
#     #output:
#     #20,18,16,14,12,10,8,6,4


# #Task 3:
# #print the odd number from 1 to 15 using for loop .
# for i in range(1,16):
#     if i%2!=0:
#         print(f"Odd number from 1 to 15: {i}")

# #second method:
# for i in range(1,16,2):
#     print(f"Odd number from 1 to 15: {i}")
# #output:
# #1,3,5,7,9,11,13,15
#use for decending order:
# for i in range(21,1,-2):
#     print(f"Odd number from 20 to 2: {i}")
#     #output:
#     #20,18,16,14,12,10,8,6,4

# #Task 4:
# #print the each character of the string "python" .
# text = "python"
# for char in text:
#     print(f"Character: {char}")
# #output:
# #Character: p
# #Character: y
# #Character: t
# #Character: h
# #Character: o
# #Character: n

# #Task 5:
# #print all item in the list using for loop.
# data = [ "Data", "science", "AI"]
# for item in data:
#     print(f"Item: {item}")
# #output:
# #Item: Data
# #Item: science
# #Item: AI


# #Task 6:
# #find the sum of number from 1 to 10
# sum = 0
# for i in range(1, 11):
#     sum += i
# print(f"Sum of numbers from 1 to 10: {sum}")
# #output:
# #Sum of numbers from 1 to 10: 55

# #Task 7:
# #write the multiplication table of 5 using for loop.
# number = 5
# for i in range(1, 11):
#     mul = number * i
#     print(f"{number} x {i} = {mul}")
# #output:
# #5 x 1 = 5
# #5 x 2 = 10
# #5 x 3 = 15
# #5 x 4 = 20
# #5 x 5 = 25
# #5 x 6 = 30
# #5 x 7 = 35
# #5 x 8 = 40
# #5 x 9 = 45
# #5 x 10 = 50
# #f is called formated string.

# #Task 8:
# #count the how many vowels in the string.
# text = "kashish"
# vowels = "aeiouAEIOU"
# count = 0
# for char in text:
#     if char in vowels:
#         count += 1
# print(f"Number of vowels in the string: {count}")
# #output:
# #Number of vowels in the string: 2

# #Task 9:
# #print the number in reverse order from 10 to 1 using for loop.
# for i in range(10, 0, -1):
#     print(f"Reverse order from 10 to 1: {i}")
#     #output:10,9,8,7,6,5,4,3,2,1
    
#Task 10:
#write the print the square of number from 1 to 5 using for loop.
for i in range(1, 6):
    square = i ** 2
    print(f"Square of {i} is: {square}")

#second method:
for i in range(1, 6):
    print(f"Square of {i} is: {i*i}")
    #output:
    #Square of 1 is: 1
    #Square of 2 is: 4
    #Square of 3 is: 9
    #Square of 4 is: 16
    #Square of 5 is: 25