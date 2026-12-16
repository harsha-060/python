num1 = int(input("enter num1 : "))
num2 = int(input("enter num2 : "))

num1 = float(num1)
num2 = float(num2)

sum = num1 + num2
diff = num1 - num2 
mul = num1 * num2

print(sum)
print(diff)
print(mul)

if num2 != 0:
    div = num1 / num2
    flr_div = num1 //num2
    remdr = num1 % num2
    
    print(flr_div)
    print(remdr)
    print(div)
else:
    print("Division by zero is not allowed.")





