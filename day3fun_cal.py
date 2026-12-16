num1 = int(input("enter frist number :"))
num2 = int(input("enter second number :"))

def sum(num1,num2):
    return num1 + num2
addition = sum(num1,num2)

print("addition:",addition)

 
def sub(num1,num2):
    return num1 - num2
subtraction = sub(num1,num2)
print("subtraction:",subtraction)

def mul(num1,num2):
    return num1 * num2
multiplication =  mul(num1,num2)
print("multiplication:",multiplication)


def div(num1,num2):
    return num1 / num2

if num2 != 0:
    division = div(num1,num2)
    print("division:",division)
else:
    print("not divisible by zero ")
    