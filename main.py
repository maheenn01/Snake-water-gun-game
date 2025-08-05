'''
1 = snake
0 = gun
-1 = water

'''
import random
computer = random.choice([-1,0,1])
userChoice = input("enter your choice: ")
dict = { "snake":1, "gun":0, "water":-1 }
reverseDict = { 1:"snake", 0:"gun", -1:"water"}
user = dict[userChoice]
print(f"you chose {reverseDict[user]}")
print(f"computer chose {reverseDict[computer]}")
if(computer == user):
    print("it's a draw")
else:
    if(computer == -1 and user == 1):
        print("you win!")
    
    elif(computer == -1 and user == 0):
        print("you lose!")
    
    elif(computer == 0 and user == 1):
        print("you lose!")             

    elif(computer == 0 and user == -1):
        print("you win!")             

    elif(computer == 1 and user == 0):
        print("you win!")             

    elif(computer == 1 and user == -1):
        print("you lose!")             

    else:
        print("something went wrong!")             