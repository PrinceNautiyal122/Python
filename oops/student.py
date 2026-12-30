class student:
  def __init__(self,name,age,grade):
    self.name=name
    self.age=age
    self.grade=grade

#creating object
stu1=student('Rakesh',100,'A+')
stu2=student('Kaplesh',50,'C')

print(stu1.name,stu1.age,stu1.grade)
print(stu2.name,stu2.age,stu2.grade)
