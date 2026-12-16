num = int(input("enter  how many number: "))
total_even = 0
total_odd = 0
total_sum = 0


for i in range(1,num + 1):
    
        
        
    box = int(input(f"enter {i} number : "))
    
    

    if box % 2 == 0:
        total_even = total_even + 1
        
        
    else:
       total_odd = total_odd + 1
       
    total_sum = total_sum + box
    
  
    if i == 1:
        largest = box
        smallest = box
    
    if box > largest:
        largest = box  
        
    if box < smallest:
        smallest = box


print("even numbers =",total_even)        
print("odd numbers =", total_odd)
print ("total sum of all numbers =",total_sum)
print("entered largest amount is = ", largest)
print("entered smallest amount is = ",smallest)
