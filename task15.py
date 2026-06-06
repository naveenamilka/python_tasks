#break statement
for i in range(15):
    if i==8:
        break
    print(i)#0 1 2 3 4 5 6 7
print(f"last iteration:{i}")#last iteration:8
#continue statement
for i in range(10):
    if i==5:
        continue
    print(i)#0 1 2 3 4 6 7 8 9
print(f"last iteration:{i}")#last iteration:9
#pass statement
for i in range(10):
    pass#output null