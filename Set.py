#set{} or set() #set is unordered and immutable
colors={"red","green","blue","yellow"}
print(colors)
print(type(colors))
#print(colors[0])
#for variableName in array:
# print(variableName)
for x in colors:
    print(x)  # (x) can be any letter. it is a variable
print("*******************")
colors.add("black")
print(colors)
# items in a set cannot be changed
# colors.pop(0)
# colors.remove("red")
# print(colors)
# print(len(colors))


#check if an item exists in the array(set)
print("black" in colors)  #membership(boolean(true or false))
if("blue" in colors or "black" in colors):
    print("blue is in color")
else:
    print("the criteria is not true")

x={1,2,3,4,5}
colors.update(x)
print(colors)
y=set((6,7,8)) #set() #calling bracket
print(type(y))
print(y)
# using some of the set built in method
z=x.union(y).union(colors)
print(z)
print(x.difference(y))
print(x.difference_update(y))
r=x.difference(y)
print(r)

if(x.difference_update(y)==None):
    print("there is no difference")

#check out intersection
p=(x.intersection(y))
print(p)


#using set operators for methods
# | means union, &,-,+ (|=pipe method)
stateInNigeria={"Lagos","Ibadan","Ekiti"}
x={2,4,6,8,10,12}
y={10,12,14,16,18}
print("x-y", x-y)
print("y-x", y-x)
print("x|stateInNigeria",x|stateInNigeria)
print("x&y", x&y)
# print("x+y", x+y)
print("x+y", x, y)

print("**************************************")
#Exercise solution
oddNumber={5,9,3,7,"x","y"}
evenNumber={"x",2,4,8,10,"y"}
primeNumber={2,7,3,11,13,"y"}

print("universal set:", oddNumber| evenNumber| primeNumber)
U=oddNumber| evenNumber| primeNumber
print("evenNumber and primeNumbr:", evenNumber & primeNumber)
print("not oddNumber:",U & evenNumber)

print("odd intersect evenNumber:", oddNumber & evenNumber)
