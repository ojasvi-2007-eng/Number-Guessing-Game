import random
print("==========NUMBER GUESSING GAME==========")
print("**********GUESS NUMBER BETWEEB 1 TO 100**********")
secret=random.randint(1,100)
count=0
while True:
    guess=int(input("Enter a number:"))
    count+=1
    if guess==secret:
        print("You won!")
        print(f"You have guessed it in {count} times")
        break
    elif guess < secret:
        print("Think large")
    else:
        print("Think Small")