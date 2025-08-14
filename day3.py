print("kamal")
class details:
      sn1="null";
      sb1="null";
      sd1="null";
      def __init__(self,sn,sb,sd):
         self.sn1=sn;
         self.sb1=sb;
         self.sd1=sd;

class student(details):
      def __init__(self,sn,sb,sd,sp):
          super().__init__(sn,sb,sd)
          self.sp1=sp;
      def display(self):
          print("NAME: ",self.sn1)
          print("D.O.B: ",self.sb1)
          print("DEPT: ",self.sd1)
          print("PHON.NO: ",self.sp1)

o=student("kamal","30/01/2006","AIDS","948")
o.display()
