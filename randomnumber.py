#This is the program to generate the random numbers 
import random 
user_question=input("Quesitons")
random_choice=random.randint(1,9)
if(random_choice==1):
  print("Yes - definitely")
elif(random_choice==2):
  print("It is decidedly so. ")
elif(random_choice==3):
  print("Without a doubt.")
elif(random_choice==4):
  print("Reply hazy, try again.")
elif(random_choice==5):
  print("Ask again later.")
elif(random_choice==6):
  print("Better not tell you now.")
elif(random_choice==7):
  print("My sources say no.")
elif(random_choice==8):
  print("Outlook not so good.")
else:
  print("Very doubtful.")
