acc_pin = int(5677) 
acc_bal = int(10000)

enter_pin = int(input("enter ur pin:"))
if acc_pin == enter_pin :
    withdraw_amt = int(input ("enter withdrawal amount : "))
    if withdraw_amt <= acc_bal :
        
        result = acc_bal - withdraw_amt
        print("withdraw_amt : ",withdraw_amt)
        
        print("Remaning Balance :",result)
        
        
    
    else:
        print("insufficient balance.")
else:
    print(" invalid pin ")
        
    
