dictionary_1={1:"navi",2:"reddy",3:"littu",4:"kruthi"}
sample={5:"dhruthi"}
dictionary_1.update(sample)
print(dictionary_1)

dictionary_2={"name":"laptop","brand":"dell","price":12000}
print(dictionary_2.get("price"))
print(dictionary_2["price"])

dictionary_3={"name":"python","age":30,"city":"bhimavaram"}
print(dictionary_3.pop("city"))
print(dictionary_3)


dictionary_4={"name":"python","age":30,"city":"bhimavaram"}
print(dictionary_4.keys())
print(dictionary_4.values())

#exercise1:-
dict_1={1:"vasu",2:"sudha",3:"littu"}
sample1={4:"reddy",5:"reddy"}
dict_1.update(sample1)
print(dict_1)

#exercise2:-
dict_2={1:1,2:2,3:3}
print(dict_2.get(1))
print(dict_2[1])

#exercise3:-
dict_3={1:1,2:2,3:3}
print(dict_3.pop(1))
print(dict_3)

#exercise4
dict_4={1:2,3:4,5:7,8:9}
print(dict_4.keys())
print(dict_4.values())