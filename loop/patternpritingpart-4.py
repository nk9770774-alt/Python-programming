num=int(input("Enter an integer:"))
for i in range((2*num)-1):
    print("*",end=" ")
print()
num -=1
for i in range(1,num+1):
    for j in range(num-i+1):
        print("*",end=" ")
    for j in range(2*i-1):
        print(" ",end=" ")
    for j in range(num-i+1):
        print("*",end=" ")
    print()
#bridge
num=int(input("Enter an integer:"))
for i in range(1,num+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()