num=int(input("Enter the rows:"))
n=int(input("Enter number:"))
for i in range(1,num+1):
    for j in range(1,n+1):
        print(i,end=" ")
    print()
# 1111
# 2222
# 3333
# 4444
num=int(input("Enter the rows:"))
n=int(input("Enter number:"))
for i in range(1,num+1):
    for j in range(1,n+1):
        print(chr(i+64),end=" ")
    print()
# AAAA
# BBBB
# CCCC
# DDDD
num=int(input("Enter the rows:"))
n=int(input("Enter number:"))
for i in range(1,num+1):
    for j in range(1,n+1):
        print(chr(i+96),end=" ")
    print()
# aaaaaaaaa
# bbbbbbbbb
# ccccccccc
# ddddddddd
num=int(input("Enter the rows:"))
for i in range(1,num+1):
    for j in range(1,i+1):
        print(chr(j+64),end=" ")
    print()
# A
# AB
# ABC
# ABCD
num=int(input("Enter the rows:"))
for i in range(1,num+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
# 1
# 12
# 123
# 1234
# 12345
num=int(input("Enter the rows:"))
for i in range(1,num+1):
    for j in range(1,i+1):
        if(i % 2==0): print(chr(j+64),end=" ")
        else:   print(j,end=" ")
    print()
# 1
# AB
# 123
# ABCD
# 12345
num=int(input("Enter the rows:"))
for i in range(num,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
# **********
# ********
# *****
# ***
# *
num=int(input("Enter the rows:"))
for i in range(num,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
# 1 2 3 4
# 1 2 3
# 1 2
# 1
# a b c d
# a b c 
# a b 
# a