list=[1,2,3,4,5,6,7]
result=[list[i] for i in range(len(list)) if i%2==0]
print(result)
print(list)