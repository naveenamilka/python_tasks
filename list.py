#exercise1:-
list_1=[1,2,3]
list_2=[4,5,6]
result=list_1+list_2
print(result)


#exercise2:-
list=[1,2,3]
result=list*3
print(result)

#exercise3:-
list=[1,2,3,4,5,6,7]
result=[list[i] for i in range(len(list)) if i%2==0]
print(result)
print(list)

#exercise4:-
list_insert=[1,2,3,4,5]
list_insert.insert(0,12)
list_insert.insert(0,11)
list_insert.insert(0,10)

print(list_insert)

#listcomprehensions:-
print([x**2 for x in range(1,11)])
print([x for x in range(1,21) if x%2==0])
words=["apple","banana","cherry","date"]
length=[len(word) for word in words]
print(length)