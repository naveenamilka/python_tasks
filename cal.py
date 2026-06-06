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

