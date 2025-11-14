import random
#this is easy level where the letters numbers are in sequence one after another for hard version we need a mix of letters numbers without any variation
letters=['a','b','c','d','e','f','g','h','i','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 
 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','#','$','@','%','&','*','()']
print("Welcome to password generator!")
nr_letters=int(input(f"How many letters would you like to enter in your password\n"))
nr_numbers=int(input(f"How many numbers would you like to enter in your password\n"))
nr_symbols=int(input(f"How many symbols would you like to enter in your password\n"))
l=""
for i in range(0,nr_letters):
    x=random.choice(letters)
    l=l+x
for i in range(0,nr_numbers):
    c=random.choice(numbers)
    l=(l+c)
for i in range(0,nr_symbols):
    v=random.choice(symbols)
    l=(l+v)
print("The length of your password is:",len(l))
print("your password is:",l)
#hard level
l_list=[]
for i in range(0,nr_letters):
    x=random.choice(letters)
    l_list.append(x)
for i in range(0,nr_numbers):
    c=random.choice(numbers)
    l_list.append(c)
for i in range(0,nr_symbols):
    v=random.choice(symbols)
    l_list.append(v)
print("The lenght of your password is:",len(l_list))
print("your password is:",l)
random.shuffle(l_list)
print(l_list)