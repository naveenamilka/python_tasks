print("NAVEENAREDDYMILKA")
#single line comments are used to describe only single line execution
"""multi line comments
   used to describe entire problem
 """
list_1=[12,13.5,"pythonlife"]
print(list_1)


set_1={1,2,3}
print(set_1)

str_1="navi"
str_2="reddy"
result=str_1+str_2
print(result)

#if=[1,2,3]
#print(if) #invalid syntax

variable_1=int(input("enter a number"))
variable_2=input("enter string:")
print(variable_1,variable_2)

type_con=float(input("enter a number:"))
sample=int(type_con)
print(sample)
print(type(sample))

type_con1=int(input("enter a number"))
sample1=str(type_con1)
print(sample1)
print(type(sample1))
#take input age
age=int(input("enter age:"))
#display the output
print("your age is:",age)

print("*")
print("**")
print("***")
print("****")

string="35"
sample3=float(string)
print(sample3)
print(type(sample3))

user_age=input("enter age:")
sample4=int(user_age)
sample4+=5
print(sample4)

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


