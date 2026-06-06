#break statement
for i in range(10):
    if i==5:
        break
    print(i)#0 1 2 3 4
print(f"last iteration:{i}")#last iteration 5
#continue statement
for i in range(8):
    if i==4:
        continue
    print(i)#0 1 2 3 5 6 7
print(f"last iteration:{i}")#last iteration:7
#pass statement
for i in range(10):
    pass
