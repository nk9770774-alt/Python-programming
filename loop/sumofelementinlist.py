# sum of list element
list=[10,20,30,40,50,60,70]
sum=0
for i in list:
    sum = sum+i
print("sum = ",sum)

# Sum of N natural Number
n=int(input("Enter your name:"))
sum=0
for i in range(1,n+1):
    sum=sum+i
print("Sum = ",sum)
# count vowel in string
string=input("Enter the string:")
count=0
for ch in string:
    if ch.lower() in "aeiou":
        count=count+1
print("count = ",count)

# Method-2
string=input("Enter the string:")
count=0
for ch in string:
    if ch.lower()=="a" or ch.lower()=="e" or ch.lower()=="i" or ch.lower()=="o" or ch.lower()=="u":
        count=count+1
print("count = ",count)
# find digit in string
string=input("Enter the string:")
for ch in string:
    if ch.isdigit():#imp
        print(ch,end=" ")
