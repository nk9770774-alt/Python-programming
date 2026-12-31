num=int(input("Enter the rows:"))
n=int(input("Enter number:"))
for i in range(1,num+1):
    for j in range(1,n+1):
        if(i==1 or j==n or i==num or j==1):
            print("*",end=" ")
        else: print(" ",end=" ")
    print()

# * * * * ** 
# *        *
# *        *
# *        *
# * * * * **
num=int(input("Enter number:"))
mid=num//2 #imp
for i in range(num):
    for j in range(num):
        if(i==mid or j==mid):#imp
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
#  star plus

num=int(input("Enter number:"))#odd number
for i in range(num):
    for j in range(num):
        if(i==j or i+j==num-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

#star cross

n=int(input("Enter an integer:"))
for i in range(n):
    for j in range(i+1):
        if(i+j) % 2 == 0:
            print(1,end= " ")
        else: print(0,end=" ")
    print()

#Binary triangle

num=int(input("Enter the number:"))
for i in range(1,num+1):
    for j in range(num-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()  

num=int(input("Enter the number:"))
for i in range(1,num+1):
    for j in range(num-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()            
        # 1
    #    12
    #  123
    # 1234

num=int(input("Enter the number:"))
for i in range(1,num+1):
    for j in range(num-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(chr(i+64),end=" ")
    print()    

        #   A
        #  BB
        # CCC
        #DDDD
       
num=int(input("Enter the integer"))
for i in range(num):
    for j in range(num- i + 1):
        print(" ",end=" ")
    for k in range(num):
        print("*",end=" ")
    print()

#Rhombus

num=int(input("Enter an integer:"))
for i in range(1,num+1):
    for j in range(2*i-1):
        print("*",end=" ")
    print()
# *
# ***
# *****
# *******

num=int(input("Enter an integer:"))
for i in range(1,num+1):
    for j in range(num-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()

# Half pyramid

num=int(input("Enter an integer:"))
for i in range(num,0,-1):
    for j in range(num-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()

# ulta pyramid


#combine pyramid

num=int(input("Enter an integer:"))
for i in range(1,num+1):
    for j in range(num-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()
for i in range(num-1,0,-1):
    for j in range(num-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()
