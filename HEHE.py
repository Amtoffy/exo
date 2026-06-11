import random
A =random.randint(0 ,100)
x=input("enter a number between one and one hundred")
y=int(x)
while A != y:
    if y < A:
         print("too low")
    elif y > A :
        print("too hight")

    x=input ("enter a number between one and one hundred")
    y=int(x)

if y==A:
    print(" correct ")