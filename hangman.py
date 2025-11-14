import random
word_list = [
    "python", "hangman", "challenge", "puzzle", "developer",
    "keyboard", "function", "variable", "syntax", "iteration",
    "loop", "condition", "compile", "debug", "integer",
    "string", "boolean", "module", "object", "class",
    "inheritance", "exception", "library", "framework", "algorithm",
    "recursion", "binary", "decimal", "array", "dictionary",
    "tuple", "lambda", "parameter", "argument", "operator",
    "instance", "method", "constructor", "virtual", "package",
    "thread", "process", "stack", "queue", "memory",
    "pointer", "compile", "execute", "runtime", "syntax"
]
print("WELCOME TO THE HANGMAN GAME :")
lives=6
a=random.choice(word_list)
b=len(a)
placeholder=""
for i in range(0,b):
    placeholder+="_"
print(placeholder)
game_over=False
correct_letters=[]
while not game_over:
    guess=input("Enter a letter\n")
    m=guess.lower()
    display=""
    for i in a:
        if(i==guess):
            display+=i
            correct_letters.append(guess)
        elif i in correct_letters:
            display+=i
        else:
            display+="_"
    print(display)
    if guess not in a:
        lives-=1
        print("no of lives=",lives)
        if lives==0:
            print("*************YOU LOSE**************")
            game_over=True
    if "_" not in display:
        game_over=True
        print("YOU WIN!!!!!!!!!!!!!!")