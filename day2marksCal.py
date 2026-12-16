
result = 0
x = int(input("enter number of subjects:"))
for i in range(1,x+1):
    
    marks = int(input("entr sub marks:"))
    result = marks  + result
    
average = (result / x) 

print(result)
print(average)
     