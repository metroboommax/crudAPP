def FunctionName():
    print("Good afternoon class")
    num1=30
    num2=50
    result=num1+num2
    name=input("enter your name here : ")
    print("good day", name)
FunctionName()

# function with arguement
def greet(name):
    print("Good day", name)

def add_me(num1, num2):
    result = num1 +num2
    print("sum:", result)
    return result
#Example calls using arguements
# greet(input("enter name here : "))
add_me(30, 50)

def add(num1, num2):
    print(num1 + num2)
add(40, 30)

#A function with a default arguement
def color(name="red"):
    say="my favourite color is ",name
    print(say)
color()
color("yellow")
color("pink")

#EX1: a program with function to display the largest interger amomgs three integer
def largest_Integer():
    num1=int(input("enter the first number here : "))
    num2=int(input("enter the second number here : "))
    num3=int(input("enter the third number here : "))
    if(num1>num2 and num1>num3):
        print("The largest is ", num1)
    elif(num2>num1 and num2>num3):
        print("The largest is ", num2)
    elif(num3>num1 and num3>num2):
        print("The largest is ", num3)

largest_Integer()
#OR
def largest_of_three(a, b, c):
    #return the largest of three integers
    if a>=b and a>=c:
        return a
    if b>= a and b>= c:
        return b
    return c 

if __name__ == "__main__":
    try:
        a=int(input("Enter the first integer: "))
        b=int(input("Enter the second integer here:"))
        c=int(input("Enter the third integer here: "))
    except ValueError:
        print("Please enter valid integer.")
    else:
        print("The largest integer is", largest_of_three(a, b, c))

#Lambda fuction Lambda arguement: expression
def add():
    n=20
    n1=30
    print(n + n1)
add()

add=lambda n , n1 :n + n1
print(add(20,30))

greet=lambda n="good afternoon":n
print(greet())