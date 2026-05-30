import random 
print("Welcome To Ston, paper, scissor Game ;")

choose = ["stone", "paper", "scissor"]

You = input("Enter Stone or Paper or scissor: ")
computer  = random.choice(choose)
print("Computer Choose :",computer)

if(You == computer):
    print("match is Tie!")
elif(You == "stone" and computer == "paper"):
    print("computer wins!")
elif(You == "paper" and computer == "scissor" ):
    print("computer Wins!")
elif(You == "scissor" and computer == "stone" ):
    print("computer Wins!")

elif(computer == "stone" and You == "paper"):
    print("You wins!")
elif(computer == "paper" and You == "scissor" ):
    print("You Wins!")
elif(computer == "scissor" and You == "stone" ):
    print("You Wins!")
else:
    print("Invalid input!")