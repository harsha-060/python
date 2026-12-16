"""

x = 100

def test():
    print(x)

test()
print(x)

def test():
    y = 50
    print(y)

test()

x = 100  # Global variable

def test():
    y = 50  # Local variable
    print(x)
    print(y)

test()

balance = 1000

def withdraw():
    global balance
    balance = 500

withdraw()
print(balance)

a = 10

def first():
    a = 20
    print("A:", a)

def second():
    print("B:", a)

first()
second()

print("C:", a)
"""


def deposit(balance,amount):
    return  amount + balance
amount = int(input(" enter deposit amount:"))
balance = 5000
total_balance  = deposit(balance,amount)

print("before deposit = ",balance)
print("after deposit = ",total_balance)    
    