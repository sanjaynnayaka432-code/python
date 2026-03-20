# n=10
# n+=10#n=n+10#assignment operator
# print(n)

# a=20
# b=30
# print(a==b)#comparison operator
# print(a!=b)
# print(a>b)
# print(a<b)
# print(a>=b)
# print(a<=b)

# print(1>2 and 3>4)#logical operator  
# print(2>1 or 3>4)
# print(not(1>2))
# print(not(2>1))

# a="Sanjay"
# a2="kumar"
# print(("S" in a) and ("z" in a2))#membership operator
# print(("S" in a) or ("z" in a2))
# print(not("S" in a))


# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# print("Both > 10:", a > 10 and b > 10)
# print("At least one < 5:", a < 5 or b < 5)
# print("First is NOT greater than second:", not (a > b))

# a = int(input("Enter the age: "))
# print("you are adult: ",a >= 18)


# text = input("Enter a string: ")
# print("'a' in string:", 'a' in text)
# print("'Python' NOT in string:", 'Python' not in text)

# a = int(input("Enter first integer: "))
# b = int(input("Enter second integer: "))
# print("a & b =", a & b)
# print("a | b =", a | b)
# print("a ^ b =", a ^ b)
# print("a << 2 =", a << 2)
# print("b >> 1 =", b >> 1)


#list is a collection of items which is ordered,mutable,changeable. It allows duplicate members.
# items=["apple", "banana", "cherry"]#list
# print(items[0])#indexing

# items.pop(1)#removing last element
# print(items)

# items.append("grapes")#adding element
# print(items)

# print(items[-1])#negative indexing

# items.remove("banana")#removing element by value
# print(items)

#items.insert(2,"orange")#inserting element at specific position
#print(items)

# items[0]='kiwi'#modifying element
# print(items)

# l=[10,20,30,40,50,60]
# print(l[0:4])#slicing
# print(l[2:5])#slicing from index 2 to 5
# print(l[0:])

# items=["apple", "banana", "cherry"]
# print(len(items))

# items=[20,10,40,30,50,60]
# print(sorted(items))#sorting list

# a=(10,20)
# print(sum(a))

# items=["apple", "banana", "cherry","apple"]
# print(items.index("banana"))#finding index of element)

# print(items.count("apple"))#counting number of occurrences of element
# rev=items.reverse()#reversing list
# print(items)

# items.sort()
# print(items)

# n=[10,20,[3,4],[5,6]]
# print(n)#accessing nested list element
# print(n[2][0])#accessing nested list element

# list=[4,5,8,6,4,]
# list.append(10)
# list.insert(1,90)
# list.pop(2)
# print(list[0:])

l=[9,8,7,4,5,2,]
l.sort()
print(l)
l.reverse()
print(l)