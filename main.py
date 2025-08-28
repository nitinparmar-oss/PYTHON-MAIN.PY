#project to create a snake,water and gun game
import random
'''0 foor gun
-1 for water
1 for snake'''

computer=random.choice([0,-1,1])         #creating a random choice number
youstr=input("enter a choice: ")     #for taking input from the user...
youdict={"s":1,"w":-1,"g":0}                    #using a dictionary
reversedict={1:"snake",-1:"water",0:"gun"}

you=youdict[youstr]

print(f"you choose{reversedict[you]}\n computer choose{reversedict[computer]}")
#using a if else for various conditions.!
if(computer==you):
    print("match is draw!!!!")
else:
    if(computer==1 and you==-1):
        print("you lose")
    elif(computer==-1 and you==1):
        print("you win")
    elif(computer==0 and you==-1):
        print("you win")
    elif(computer==-1 and you==0):
        print("you lose")
    elif(computer==0 and you==1):
        print("you lose")
    elif(computer==1 and you==0):
        print("you win")
    else:
        print("something went wrong!!1")



