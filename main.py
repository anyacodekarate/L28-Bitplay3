a=56
b=12
print("Before swapping : a=",a,"b=",b)
a=a+b
b=a-b
a=a-b
print("After swapping : a=",a,"b=",b)

a=56
b=12
print("Before swapping : a=",a,"b=",b)
a=a^b
b=a^b
a=a^b
print("After swapping : a=",a,"b=",b)

print("Left shift")
print("3 << 1=",3<<1)
print("3 << 2=",3<<2)
print("3 << 3=",3<<3)
print("3 << 4=",3<<4)
print("3 << 5=",3<<5)

print((50<0)^(2<0))
print((-50<0)^(2<0))
print((50<0)^(-2<0))
print((-50<0)^(-2<0))

def divide(a,b):
    negative=(a<0)^(b<0)
    a=abs(a)
    b=abs(b)
    count=0
    while a>=b:
        a=a-b
        count+=1
    if negative:
        count=-count
    return count

print("70/2=",divide(70,2))
print("-70/2=",divide(-70,2))
print("70/-2=",divide(70,-2))
print("-70/-2=",divide(-70,-2))



