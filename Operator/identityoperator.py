#identity operators are used to check wheather two variables refer to the same object in memory  or not

# is operator
#is operator return  true if both variables refer to the same object

# a=[10,20,30,40,50,60]
# b=a#same object
# print( a is b) 

#is not  operator return true if both varibles refer to the diffrent object

# a=[10,20,30,40,50,60]
# b=[10,20,30,40,50,60]#diffrent object
# print( a is not b) 

# print()

# diffrence between is and ==
# is ---> check same object 
# ==  ----> check same value
a=10 
b=10
print(id(a))
print(id(b))
print(a==b)
print(a is b)

print()

x=[10,20,30,40,50,60]
y=[10,20,30,40,50,60]
print(id(x))
print(id(y))
print(x==y)
print(x is y)