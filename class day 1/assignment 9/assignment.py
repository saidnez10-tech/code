print("=====MY DIAMOND PATTERN=====")
row_size=int(input("enter a number"))
if row_size%2==0:
    half_rows=row_size//2
else:
    half_rows=row_size//2+1
space=half_rows-1
for i in range(1,half_rows+1):
    for j in range(1,space+1):
        print(" ",end="")
        space=space-1
        number=1
    for j in range(2*i-1):
        print(number,end="")
        number=number+1
    print()
space=1
for i in range(1,half_rows):
    for j in range(1, space+1):
        print(" ", end="")
    space=space+1
    number=1
    for j in range(1,2*(half_rows-i)):
        print(number,end="")
        number=number+1
    print()