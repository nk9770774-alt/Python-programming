a=int(input("Enter an number:"))
b=int(input("Enter an number:"))
op=input("Enter an number:")
if(op=='+'):
    print("Addition = ",a+b)
elif(op=='-'):
    print("Subtraction = ",a-b)
elif(op=='*'):
    print("Multiplication = ",a*b)
elif(op=='/'):
    print("Division = ",a/b)
else:
    print("Invalid operator")
