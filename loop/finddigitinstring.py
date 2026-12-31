#count digit in a string
string=input("Enter the string:")
for ch in string:
    if ch.isdigit():
        print(ch,end=" ")
#factorial of a number
num=int(input("Enter the number:"))
fact=1
for i in range(1,num+1):
    fact=fact*i
print("Factorial = ",fact,"%")
# find the nth fibonacci series
num=int(input("Enter the number:"))
a=0
b=1
for i in range(num):
    print(a,end=" ")
    c=a+b
    a=b
    b=c
# find the nth fibonacci Number
num=int(input("Enter the number:"))
a=0
b=1
for i in range(num):
    c=a+b
    a=b
    b=c
print(a,end=" ")




