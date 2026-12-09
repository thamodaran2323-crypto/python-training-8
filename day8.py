#List method
#i.append()
n=[1,2,3]
n.append(4)
print(n)

#ii.insert()
n.insert(1,100)
print(n)

#iii.extend()
a=[10,20,30]
b=[40,50]
a.extend(b)
print(a)

#iv.remove()
n=[10,20,30,20]
n.remove(20)
print(n)
print("------------------x--------------------")
#problem
#i.list of 10 numbers
a=[]
for i in range(10):
    b=int(input("Enter the num:"))
    a.append(b)
print("inputs :",a)

#ii.largest
a.sort(reverse=True)
print(a)

#iii.smallest
a.sort()
print(a)

#iv.sum
sum=0
for i in a:
    sum+=i
print(sum)

#v.even & odd num in list
ec=0
oc=0
for i in a:
    if(i%2==0):
        ec+=1
    else:
        oc+=1
print("even count:",ec)
print("odd count:",oc)

#vi.reverse list
b=[12,'thamo',True,5.89]

print(b[::-1])

#vii.second largest
a=[1,23,4,5,2,8,7,1,5,2]
a.sort(reverse=True)
print(a)
print(a[1])

#viii.remove duplicate
b=set(a)
print(b)



















