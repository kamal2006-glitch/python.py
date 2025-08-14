class A:
    def __init__(self,a):
        self.name=a


class B():
    def __init__(self,b):
        self.age=b

class C():
     def __init__(self,c):
        self.id1=c
class D(A,B,C):
      def __init__(self,a,b,c,d):
          A.__init__(self,a)
          B.__init__(self,b)
          C.__init__(self,c)
          self.mark=d

      def get(self):
          print("name : ",self.name)
          print("age : ",self.age)
          print("ID : ",self.id1)
          print("MARK: ",self.mark)

a=input("enter a name:")
b=int(input("enter age: "))
c=input("enter a id:")
d=int(input("enter a mark:"))
o=D(a,b,c,d)
o.get()
