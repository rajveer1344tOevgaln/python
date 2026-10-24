# wap to cheak if a number is multiple of 7 or not.

number = int(input("ENTER NUMBER :"))
num = number % 7
if(num == 0):
  print(number,": number is multiple of 7.")
else:
    print(number,": number is not multiple of 7.")