# prime Nummber using while loop
num=int(input("Enter the number:"))
if(num ==0 or num==1):
    print("Nither prime nor composite")
else:
    i=2
    flag=False
    while(i<num):
        if(num % i == 0):
            flag=True
            break
        i=i+1
    if(flag==False):
        print("Prime Number")
    else:
        print("composite Number")

# #print Number from N to 1
num=int(input("Enter the number:"))
i=num
while(i>=1):
    print(i,end=" ")
    i=i-1
# Multiplication table for n number
num=int(input("Enter the number:"))
i=1
while(i<=10):
    print(num*i,end=" ")
    i=i+1
# search a number using while loop in tuple
x=int(input("Enter the number:"))
tuple=(10,20,30,40,50,60,70,80,90,100)
i=0
flag=False
while(i<len(tuple)):
    if(tuple[i]==x):
        flag=True
        print("Number are found at index:",i)
        break
    i=i+1
else:
    print("Number Not Found")

#print sum of digit of a nmumber
num=int(input("Enter the number:"))
sum=0
while(num != 0):
    digit=num % 10#lastdigit
    sum=sum+digit
    num=num//10
print("sum = ",sum)
#Armostrong number or not
num=int(input("Enter the number:"))
temp=num
sum=0
while(num != 0):
    digit=num % 10#lastdigit
    sum=sum+digit*digit*digit
    num=num//10
if(temp==sum):
    print("Armostrong Number")
else:
    print("Not Armostrong number")
#Reverse of a number
num=int(input("Enter an number:"))
rev=0
while(num != 0):
    digit=num % 10
    rev=rev*10+digit
    num=num//10
print("Reverse Number:",rev)
#Polinedrom number
num=int(input("Enter an number:"))
original=num
rev=0
while(num != 0):
    digit=num % 10
    rev=rev*10+digit
    num=num//10
print("Reverse Number:",rev)
if(original==rev):
    print("Polindrome Number")
else:
    print("Not Polindrome Number")
    
#count of the digit
num=int(input("Enter the number:"))
count=0
while(num != 0):
    count=count+1
    num=num//10
    
print("count = ",count)

#Largest Number in a given Number
num=int(input("Enter an integer:"))
largest=0
while(num != 0):
    digit=num % 10
    if(largest < digit):
        largest=digit
    num=num//10
print("Largest digit = ",largest)
    