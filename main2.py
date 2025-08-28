#creatig a guesses the number game

import random
n=random.randint(1,100)
a=-1
guesses= 1
while(a!=n):
    a=int(input("Guess the number:"))
    if(a>n):
        print("lower number:")
        guesses+=1
    elif(a<n):
        print("higher number")
        guesses+=1
print(f"you guess the number{n} correctly in {guesses}attempt")