import random
import math
num=random.randint(0,10)
print("Your number is:",num)
choices=["Play video games", "Go out with your friends", "Order pizza"]
random_choices=random.choice(choices)
print("Activity for today:", random_choices)
print("Guess the number from 1 to 5")
random_number=random.randint(1,5)
print("Your number is:", random_number)
while True:
    guess=int(input("enter a number"))
    if guess==random_number:
        print("Correct")
        break
    else:
        print("Wrong, Try again")
    number=float(input("enter a decimal"))
    print(math.ceil(number))
    print(math.floor(number))
    x=3
    y=-5
    print(math.copysign(x,y))
    negative_num=int(input("enter a number"))
    print(math.fabs(negative_num))
    num1=int(input("enter a number"))
    num2=int(input("enter a number"))
    print(math.gcd(num1, num2))
