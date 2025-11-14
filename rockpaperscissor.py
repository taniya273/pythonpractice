import random
a=int(input("TYPE 0 FOR ROCK,1 FOR PAPER ,2 FOR SCISSORS\n"))
r=random.randint(0,2)
if(a==0 or r==0):
    print('''    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.(___)
''')
if(a==1 or r==1):
    print('''     _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
''')
if(a==2 or r==2):
    print('''    _______
---'   ____)____
          ______)
       __________)
      (____)
---.(___)
''')
print("computer chose",r)
if(r==0 and a==1):
    print("YOU WIN")
if(r==0 and a==0):
    print("MATCH TIE")
if(r==0 and a==2):
    print("computer wins")
if(r==2 and a==1):
    print("COUMPUTER WINS")
if(r==2 and a==0):
    print("YOU WIN")
if(r==2 and a==2):
    print("MATCH TIE")
if(r==1 and a==2):
    print("YOU WIN")
if(r==1 and a==1):
    print("MATCH TIE")
if(r==1 and a==0):
    print("computer wins")
else:
    print("inavlid input")