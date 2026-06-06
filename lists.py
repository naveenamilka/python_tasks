#1
list=[1,2,3,4,5,6,7,8,9,10,11,12]
max=0
for i in list:
    if i>max:
        max=i
print(max)
print(f"last iteration:{i}")
list_1=[0,1,2,3,4,5,6,7]
min=list_1[0]
for i in list_1:
    if i<min:
        min=i
print(min)
#3
list_2=[1,1,2,3]
print(list_2[::-1])

#5
list_5=[1,2,3,4,5,6,10,13,12,14,17,18,19]
even_count=0
for i in list_5:
    if i%2==0:
        print(i)
        even_count+=1
print("even count:",even_count)
odd_count=0
for i in list_5:
    if i%2!=0:
        print(i)
        odd_count+=1
print("odd count:",odd_count)


#6
list_6=[1,2,3,4,5,100,99,15]
list_7=[10,12,6,9,13,16]
list_8=list_6+list_7
list_8.sort()
print(list_8)