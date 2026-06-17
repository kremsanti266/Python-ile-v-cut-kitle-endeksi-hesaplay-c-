import random

hak =5 
sayac = 0
credit = 100
sayi = random.randint(0,10)
try:
    while  hak > 0 :
        hak -= 1 
        sayac += 1
        giris1 = int(input("Please enter the values correctly. "))

        if giris1 >  sayi:
            print("Please enter smaller value ")
        elif giris1 < sayi:
            print("Please enter bigger amount ")
        elif giris1 == sayi: 
            print("Congrats! You pwned the game.")
            print(f"{sayac} defada bildiniz")
            break
        if hak == 0:
            print(f"Kaybettiniz sayi {sayi}'idi ")
            
            
            
        
        
    

        
                


except ValueError:
    print("Please enter only int values")    
        
        
        
        
        
    
    

    
        


    
    
    
