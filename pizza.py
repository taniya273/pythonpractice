print("Welcome to the pizza deliveries!")
s=input("What size of pizza do you want? S,M OR L:")
p=input("Do you want pepporoni on your pizza? Y OR N:")
c=input("Do you want extra cheese on your pizza? Y OR N:")
B=0
if(s=='S'):
    B+=15
elif(s=='M'):
    B+=20
elif(s=='L'):
    B+=25
else:
    print("you have typed wrong info")
if(p=='Y'):
    if(s=='S'):
        B+=2
    else:
        B+=3
if(c=='Y'):
    B+=1

    
print("Your total bill is:",B,"$")