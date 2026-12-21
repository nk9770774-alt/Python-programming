num=int(input("Enter an number:"))
if(num % 4 == 0):
    if(num % 400 ==0):
        if(num % 100 == 0):
            print("Leap year")
        else:
            print("Not Leap Year")
    else:
        print("Leap year")
else:
    print("Not Leap year")
#method-2
if((num % 4 ==0) or (num % 400 == 0 and num % 100 != 0)):
    print("Leap year")
else:
    print("Not Leap year")