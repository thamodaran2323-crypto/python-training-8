#i
a=[]
for i in range(5):
    b=int(input("Enter values:"))
    a.append(b)
    c=tuple(a)
print(c)
print(len(c))
#ii
a=[]
for i in range(10):
    b=int(input("Enter values:"))
    a.append(b)
    a.sort()
    c=tuple(a)
print(c[0])
#iii
a=[]
for i in range(8):
    b=int(input("Enter values:"))
    a.append(b)
    a.sort(reverse=True)
    c=tuple(a)
print(c[0])
#iv
a=[]
for i in range(5):
    b=int(input("Enter values:"))
    a.append(b)
sub=0
for i in a:
    sub+=i
print("sum of subject:",sub)
#v
a=[]
for i in range(6):
    b=int(input("Enter values:"))
    a.append(b)
    a.sort()
    c=tuple(a)
print(c)

















    
    
