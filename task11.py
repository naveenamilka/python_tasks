marks=int(input("enter marks:"))
if marks>80:
    print("class first")
    if marks>90 and marks<=100:
        print("EX grade")
    elif marks>80 and marks<=90:
        print("A grade")
    else:
        print("no first class")
else:
    print("second class")
    