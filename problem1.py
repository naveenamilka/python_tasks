numbers=[25,30,20,40,15,25]
total_sum=0
i=0
while i<len(numbers):
    total_sum+=numbers[i]
    if total_sum>100:
        print("sum exceeded 100")
        break
    i+=1
    if total_sum<=100:
        print("sum of numbers:",total_sum)
    print(f"last iteration:{i}")