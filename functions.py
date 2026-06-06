def add(a,b):
    return a+b
print(add(10,10))

def square():
    x=int(input("enter a number"))
    print(x*x)
square()

import math
def factorial():
    n=int(input("enter a number:"))
    factorial=math.factorial(n)
    print(factorial)
factorial()

def maximum(numbers):
    max_val=numbers[0]
    for i in numbers:
        if i>max_val:
            max_val=i
    return max_val
print(maximum([10,12,11,0,9]))

def reverse(s):
    return s[::-1]
print(reverse("reddynavi"))

def is_prime(number):
    if number<=1:
        return False
    for i in range(2,number):
        if number%i==0:
            return False
    return True
print(is_prime(7))
print(is_prime(1))

def fibonacci(n):
    if n<=0:
        return "invalid input"
    elif n==1:
        return 0
    elif n==2:
        return 
    a,b=0,1
    for _ in range(3,n+1):
        a,b=b,a+b
    return(b)
print(fibonacci(6))

def is_palindrome(s):
    return s==s[::-1]
print(is_palindrome("madam"))
print(is_palindrome("hello"))

def sum_squares(numbers):
    total=0
    for num in numbers:
        total+=num**2
    return total
print(sum_squares((1,2,3)))

def average(numbers):
    sum=0
    n=len(numbers)
    for num in numbers:
        sum+=num
        average=sum/n
    return average
print(average([1,2,3,4]))