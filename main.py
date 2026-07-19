def add(p,q):
    return(p+q)

def subtract(p,q):
    return(p-q)

def multiply(p,q):
    return(p*q)

def divide(p,q):
    return(p/q)


try :
    num1 = int(input("enter a number"))
    num2 = int(input("enter another value"))
except ZeroDivisionError:
    print("this cannot be divided by zero")
    

print("a.add")

print("b.subtract")

print("c.multiply")

print("d.divide")

choice = input("enter a choice (a,b,c,d)")


if choice =='a':
    print(add(num1,num2))

elif choice =='b':
    print(subtract(num1,num2))

elif choice =='c':
    print(multiply(num1,num2))

elif choice =='d':
    print(divide(num1,num2))

else:
    print("invalid choice")



