# Between Number code
for num in range(2,51):
    flag=True
    for i in range(2,num):
        if(num % i == 0):
            flag=False
            break
    if(flag==True):
        print(num,end=" ")

#Full prime Number ka code

num=int(input("Enter your name:"))
if(num == 0 or num==1):
    print("Nither Prime nor comoposite")
else:
    flag=False
    for i in range(2,num): 
        if(num % i == 0):
            flag=True
            break
    if(flag==False):
        print("Prime Number")
    else:
        print("Composite Number")