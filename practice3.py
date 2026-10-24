# wap to find the greatest of 3 numbers entered by the user.
a = int(input("ENTER FIRST NUMBER :"))
b = int(input("ENTER SECOND NUMBER :"))
c = int(input("enter third number :"))
if(a>b):
    if(a>c):
         print(a,": FIRST NUMBER IS GREATER")
    else:
     print(c,": third is greater")
elif(b>c):
    print(b,": second is greater")
else:
    print(c,": third number is greater")