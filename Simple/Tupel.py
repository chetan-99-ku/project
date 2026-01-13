# ##tuple is  collection of item and immutibel
# names=("raj","rohan","Riya")
# print(names[1:3])

# print(names.index("rohan"))

a=int(input("enter the number:= "))
b=int(input("enter the number:= "))
c=int(input("enter the number:= "))
d=int(input("enter the number:= "))
if(a>=b and a>=c and a>=d ):
    print("first number is the laregest",a)
elif(b>=c and b>=d):
   print("second number is largest",b)
elif(c>=d):
   print("third number is largest",c)      
else:
   print ("forth number is largest",d)  
   