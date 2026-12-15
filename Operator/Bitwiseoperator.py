# binary oprator work on binary  Number(0s and 1s)
# they perform operation on bits

# Bitwise AND
# if any one bit is zero then the result is zero
a=int(input("Enter an number:"))
b=int(input("Enter an number:"))
print(a & b)

# Bitwise or
# if any one bit is one then the result is one
a=int(input("Enter an number:"))
b=int(input("Enter an number:"))
print(a | b)

# Bitwise Not
a=int(input("Enter an number:"))
print(~a)
~a=-(a+1)

#Bitwise XOR
#same bit = zero  &&  diffrent bit = one 
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
print(a^b)

#Bitwise leftshift
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
print(a<<b)

#Bitwise rightshift
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
print(a<<b)
