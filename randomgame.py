from random import randint
import sys
choose = randint(0,10)
while True:
    try:
        num = int(input("guess a number:"))
        if num<10:
            if num==choose:
                print('Right guess')
                break

            else:
                print('Wrong Guess!! Try Again')
                continue
    except ValueError:
        print(" Please Enter only numbers!!")