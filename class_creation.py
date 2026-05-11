class Student:
    college_name="AUS" #class variables
    def read(self,rno,name):
        self.rno=rno #instance variables
        self.name=name
    def write(self):
        print(self.rno,"\n",self.name,"\n",Student.college_name)
stu1=Student() #object creation
stu1.read(1,"mahi")
stu1.write()
