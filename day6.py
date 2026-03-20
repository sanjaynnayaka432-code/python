# genders=("male","female","others")
# print(type(genders))#tuple is an ordered collection of elements that cannot be modified
# print(genders[0])#indexing
# print(genders.index("male"))#finding index of element
# print(genders.count("male"))#counting number of occurrences of element

# print("sanjay",)

# s={10,4,3,60}  #set is an unordered collection of unique elements
# s2=set((20,40))
# s=set()#empty set
# print(s)

# s1={1,2,3}
# s2={3,4,5}
# print(s1|s2)#union
# print(s1&s2)#intersection
# print(s1-s2)#difference
# print(s1^s2)#symmetric difference

# s={1,2,3}
# s.add(4)#adding element to set
# s.remove(2)#removing element from set
# s.discard(10)   #removing element from set without raising error if element not found
# s.pop()#removing random element from set
# print(s)

# list=[]
# tuple=(1,)
# set={1,}

# t1=(0,6,7,8,5)
# t2=(1,2,3,4,5)
# print(t[1:3])#slicing tuple
# print(t1+t2)#concatenating tuples

# s1={"mango","banana","orange"}
# s2={"apple","grapes","banana"}
# print(s1|s2)#union of sets
# print(s1&s2)#intersection of sets
# print(s1-s2)#difference of sets
# print(s1^s2)#symmetric difference of sets
# s1.add("kiwi")#adding element to set
# s1.remove("banana")#removing element from set
# s1.discard("grapes")#removing element from set without raising error if element not found
# print(s1)

list=[1,2,3,4,5]
# t=tuple(list)#converting list to tuple
t=set(list)#converting list to set
t.add(6)#adding element to set
print(t)