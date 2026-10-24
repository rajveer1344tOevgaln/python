age = int(input("Enter your age :"))
branch = input("Enter your branch :").upper()
if(age >= 18 and (branch == 'CSE' or branch== 'AIML' or branch =='DS')):
    print("eligible for engineering job")
else:
    print("try for other JOBS !")
