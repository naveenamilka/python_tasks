#1
char=input("enter character:")
if char=="a" or char=="e" or char=="i" or char=="o" or char=="u":
    print("the character you entered is vowel")
else:
    print("the character you entered is not a vowel")
    
#2
age=int(input("enter age:"))
if age<=12:
    print("child")
if age>12 and age<=17:
    print("teenager")
if age>17 and age<=64:
    print("Adult")
if age>65:
    print("Senior")
#3
number=int(input("enter number:"))
if number>0:
    print("positive number")
elif number<0:
    print("negative number")
else:
    print("Zero")
#4
year=int(input("enter year:"))
if (year%4==0 and year%100!=0)or(year%400==0):
    print("leapyear")
else:
    print("not a leapyer")
#5
num_1=float(input("enter a number:"))
num_2=float(input("enter a number:"))
operator=input("enter operator(+,-,*,/):")
if operator=="+":
    result=num_1+num_2
    print(result)
elif operator=="-":
    result=num_1-num_2
    print(result)
elif operator=="*":
    result=num_1*num_2
    print(result)
elif operator=="/":
    result=num_1/num_2
    print(result)
else:
    print("enter valid operator")
#6
num=int(input("enter number:"))
result="even" if num%2==0 else "odd"
print(result)
#7
amount=float(input("enter amount:"))
discount=int(input("enter discount:"))
discount_amount=(amount*discount)/100
finalamount=amount-discount_amount
print(finalamount)
#8
weight=float(input("enter weight:"))
height=float(input("enter height:"))
BMI=weight/(height**2)
print(BMI)