
h=int(input("enter your height"))
if(h>120):
    a=int(input("Enter your age"))
    if(a>18):
        print("you have to pay $12")
        bill=12
    else:
        print("you have to pay $7")
        bill=7
    w=input("do you want a photo\n")
    if(w=="yes"):
        print("you have to pay 3$")
        b=bill+3     
else:
    print("you can't ride")
print("bill is :",b)