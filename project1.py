#PROJECT 1:SNAKE,WATER,GUN GAME
#=========================================================================='
import random
'''
1 for snake
-1 for water
0 for gun
'''
computer=random.choice([-1,0,1])
youstr=input("Enter the choice:")                    #Enter the s,w,g only
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"Snake",-1:"Water",0:"Gun"}

you = youDict[youstr]

print(f"you choice {reverseDict[you]}")
print(f"computer choice {reverseDict[computer]}")

if(computer==you):
    print("Its a draw")
else:
    if(computer==-1 and you==1):
        print("You win!!")
    elif(computer==-1 and you==0):
        print("you lose!!")
    elif(computer==1 and you==-1):
        print("you lose!!")
    elif(computer==1 and you==0):
        print("You Win!!")
    elif(computer==0 and you==-1):
        print("you lose!!")
    elif(computer==0 and you==1):
        print("you Win!!")
    else:
        print("Something went wrong")
print("Thank you for Playing")