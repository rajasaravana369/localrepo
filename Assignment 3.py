#  Task 1: Calculate Factorial Using a Function


n = int(input('Enter a number:'))

def factorial(n):

    if n==0:
       return 1
    else :
       return n*factorial(n-1)

result=factorial(n)
print('factorial of',n,'is:',result)
#print("factorial({})={}".format(n,result))


#Task 2: Using the Math Module for Calculations
print('Know Enter the value for 2 Task')
a=int(input('Enter a number:'))
from math import sqrt, log, sin
print('Square root is:',sqrt(a))
print('Logarithm is:',log(a))
print('Sine is:',sin(a))