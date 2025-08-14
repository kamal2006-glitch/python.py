"""
def clc(a,b):
    
      print("\nADD=1\nSUB=2\nMULTI=3\nDIVISION=4\n")
      n=int(input())
      match n:
         case 1:
            print("ADDITION = ",a+b)
         case 2:
            print("SUBTRACTION = ",a-b)
         case 3:
            print("MULTIPLICATION = ",a*b)
         case 4:
            print("DIVISTION = ",a/b)
         case _:
            print("DURUESH\n MATHESH:")
print("enter two numbers:")
a=int(input())
b=int(input())
clc(a,b)
"""
"""
print("enter table numbers:")
a=int(input())

for i in range(1,16):
    print(i,'x',a,'=',i*a)
"""
"""d={"a":"apple","b":"banana"}
print(d.values())
print(d.keys())
print(d["a"])
d.update({"c":"califoniya"})

print(d.values())
print(d.keys())
k=d.keys();
d1=dict.fromkeys(k,0)
print(d1)

for i in d1:
    print(i)

"""

"""d={}
d.update({"a":"apple"})
print(d)
l=[]
for i in range(5):
    m=input("enter key : ")
    l.append(m)
for i in range(5):
    od=dict.fromkeys(l,i)

print(od)
"""
"""
#list
append()
extend()
remove()
len()

"""

l=[]
l2=[]
for i in range(5):
    n=input("enter a string: ")
    l.append(n)

print(l)
for i in range(3):
    n=input("enter a string: ")
    l2.append(n)
l.extend(l2)
print(l)

l.remove(a)

print(l)
print(len(l1))

#set



















