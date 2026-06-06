import pandas as pd
import numpy as np
s1=pd.Series([10,20,30],index=["a",'b','c'],dtype="float")
print(s1)
s2=pd.DataFrame([[10,20,30,],[1,2,3],[4,5,6]],index=['i','j','k'],columns=['english','maths','science'])
print(s2)

s1 = pd.Series([10, 20, 30, 40],index=['a','b','c','d'])
s2=pd.Series([1,2,3,4])
s3=pd.Series([10,23,45],dtype="float")
s4=pd.Series({"a":10,"b":20,"c":30})
print(s2)
print(s1)
print(s3)
print(s4)

d1=pd.DataFrame([10,20,30])
print(d1)

d2=pd.DataFrame([[1,2,3],
                [4,5,6],
                [7,8,9]],columns=['english','maths','science'],index=["1","2","3"])
d2["social"]=d2["english"]+d2["maths"]
print(d2)

dic=[{"navi":100,"littu":99},{"sreeja":98,"akshu":97},{"ganga":99,"vishnu":98}]
print(pd.DataFrame(dic,index=["a","b","c"]))

#dataframe operations

d2=pd.DataFrame([[1,2,3],
                [4,5,6],
                [7,8,9]],columns=['english','maths','science'],index=["1","2","3"])
d2["social"]=d2["english"]+d2["maths"]
print(d2)

pop=d2.pop("social")
print(d2)

del d2["maths"]
print(d2)

d2.insert(2,"maths",[100,99,98])
print(d2)

#import pandas as pd

#d5 = pd.DataFrame([[1,2,3],
    #               [4,5,6],
   #                [7,8,9]],
  #                columns=['english','maths','science'],
 #                 index=["1","2","3"])

#d3 = {"english":100,"science":99,"maths":97}

#d4 = d5._append(d3, ignore_index=True)
#print(d4)

dict=pd.DataFrame({'abc':np.random.randint(2,6,size=(10)),'cde':np.random.randint(2,6,size=(10))})
print(dict)
print(dict.head())
print(dict.tail())
print(dict.info())
print(dict.describe())
print(dict.loc[9,"abc"])
print(dict.loc[4:9,["abc","cde"]])
print(dict.iloc[1,1])
print(dict.abc)
print(dict.abc.values)

dict2=pd.DataFrame([["navi",12,100000],["sreeja",11,50000]],columns=["name","id","salary"])
print(dict2)
y=dict2[dict2.salary>=100000]
print(y[["id","name"]])
#d3=dict2._append({"name":"akshu","id":13,"salary":70000},ignore_index=True)
#print(d3)

print(dict2.isnull())

