import random


play_game = "yes"

while play_game == "yes": 
        
        guessed_num = int(input ("guess number between 1 - 10 :"))
        attempt = int(0)
        
        number = random.randint(1,10)
        
        
        while  attempt != 3:
            attempt += 1
            
            if guessed_num == number :
                print ("u guessed correcct answer")   
                break
            
            elif guessed_num > number:
                print("u gessed numberr is too high ")
                
            else :
                print("u gessed number is too low")
            
            
            
            if attempt < 3:
                guessed_num = int(input("Guess again: "))
                
        
        play_game = input("do you wnat play another game yes or no :")        

if guessed_num != number:
    print(" game over! ")
    
    
    
    

        
    