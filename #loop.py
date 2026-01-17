# #loop
places=["ado-ekiti","abeokuta","ibadan","ikeja","benin","asaba"]
for p in places:
    print(p[9:13])
else:
    print("end of operation")

# # while loop
# x=0
# # while expression:
#     #statement  x+y=5,  x>y

# while x<5:
#     print("good afternoon class...",x)
#     x+=1
# places=["ado-ekiti","abeokuta","ibadan","ikeja","benin","asaba"]
# x=2
# while x < len(places):
#     print(places[x])
#     x +=2
# else:
#     print("completed")

# colors=tuple(("red","blue","green","yellow","pink"))

# for c in colors:
#     print(c)
#     if c=="yellow":
#         break
# print("*******")
# colors=tuple(("red","blue","green","yellow","pink"))
# for c in colors:
#     print(c)
#     if c=="yellow":
#         continue

# A program to store user inputted number inside a list
# user_items = []
# print("Enter items one per line. press Enter on an empty line to finish.")
# while True:
#     item = input(">").strip()
#     if item== "":
#         break
#     user_items.append(item)
# print("stored items:", user_items)

# classwork: store user input in the following
# tuple
# set


# user_items = set()
# print("Enter items one per line. press Enter on an empty line to finish.")
# while True:
#     item = input(">").strip()
#     if item== "":
#         break
#     user_items.add(item)
#     # user_items= user_items + (item,)
# print("stored items:", user_items)

# user_items =tuple()
# print("Enter items one per line. press Enter on an empty line to finish.")
# while True:
#     item = input(">").strip()
#     if item== "":
#         break
#     user_items+=(item,)
# print("stored items:", user_items)

# variable scope
# 1. local scope
# 2. global scope

# def greet():
#     global x
#     x= "ifeanyi"
#     print("good afternoon", x)
# greet()
# print(x)





