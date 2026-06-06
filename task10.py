age=int(input("enter your age:"))
if age>=35 and age<60:
    print(f"you are eligible to participate as member in election{age}")
elif age>60:
    print(f"your age is exceeded to participate as member in election{age}")
else:
    print("you are not eligible")