x=12
y=14
a=7
if(a<x) and (a<y):
    print("a is the smalest number")
elif(x<a) and (x<y):
    print("x is the smallest number")
else:
    print("y is the smallestnumber")

if(x>y) and (x>a):
    print("x is the biggest number")
elif(a>x) and (a>y):
    print("a is the biggest number")
else:
    print(" y is the biggest number")

if(y%2==0):
    print(" y is a even number")
else:
    print("y is an odd number")


s=("WELCOME TO GOMYCODE")
o=0
for x in (s):
    print(x)
    if x=="O":
        o = o+1
print(o)




