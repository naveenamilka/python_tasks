#sum of squares
sum=0
for i in range(1,6):
    result=i*i
    print(f"{i} squares {result}")
    sum+=result
print(sum)

#5 to 1
count=5
while count>0:
    print(count)
    count-=1

#table
table=int(input("enter table:"))
for i in range(1,11):

 print(f"table*{i}={table*i}")

#even numbers
sum=0
for i in range(0,11):
   if i%2==0:
      sum+=i
print(sum)
   
#sum
sum=0
number=int(input("enter a number:"))
for i in range(1,number):
   sum+=i
print(sum)

#leapyear
year=int(input("enter year:"))
if (year%4==0 and year%100!=0)or(year%400==0):
    print("leapyear")
else:
    print("not a leapyear")

    #list loop
    list=[1,2,3,4,5]
    for i in list:
       print(i)
      #-10 to -1
for i in range(-10,0):
    print(i)

#cube
number=int(input("enter number:"))
for i in range(1,number):
   result=i**3
   print(result)