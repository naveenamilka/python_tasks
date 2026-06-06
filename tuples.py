tuple_1=(1,2,3,4,True)
print(tuple_1)
print(type(tuple_1))

print(len(tuple_1))
print(tuple_1.count(4))
print(tuple_1.count(1))

a=b=c=d=1
print(a)
print(b)
print(c)
print(d)

a,b,c=9,12,23
print(a)
print(b)
print(c)

a=10
b=20
#a,b=b,a
a=a+b
b=a-b
a=a-b
print(a)
print(b)

tuple_2=(1,2,3)
tuple_3=('a','b','c')
print(tuple_2+tuple_3)
print(tuple_3*5)
print(tuple_2[2])
print(tuple_2[-1])
print(tuple_2[::-1])
print(tuple_3.index("a"))

sample=(0,1,2)
print(all(sample))
sample1=(1)
print(all(sample))

sample_1=("apple","banana")
ex="apple" in sample_1
print(ex)