num=int(input("Enter the number:"))
for i in range(1,num+1):
    for j in range(i):
        print("*",end=" ")
    print()
# *
# **
# ***
# ****
# *****
num=int(input("Enter number:"))
for i in range(num,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()
# *****
# ****
# ***
# **
# *
num=int(input("Enter the rows:"))
n=int(input("Enter the cols:"))
for i in range(1,num+1):
    for j in range(1,n+1):
        print("*",end=" ")
    print()
# **************
# **************
# **************
num=int(input("Enter the rows:"))
n=int(input("Enter number:"))
for i in range(1,num+1):
    for j in range(1,n+1):
        print(chr(j+64),end=" ")
    print()
# ABCD
# ABCD
# ABCD
# ABCD
num=int(input("Enter the rows:"))
n=int(input("Enter number:"))
for i in range(1,num+1):
    for j in range(1,n+1):
        print(chr(j+96),end=" ")
    print()
# abcd
# abcd
# abcd
# abcd