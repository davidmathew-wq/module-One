class person:
    def __init__(self,name,age):
        self.name = name
        self.age  = age
    def show_details(self):
            print("name:",self.name)
            print("age:",self.age)
class student(person):
     def __init__(self,grade,course, name, age):
          self.grade = grade
          self.course = course
          super().__init__(name, age)
     def show_details(self):
      super().show_details()
      print("grade:",self.grade)
      print("course:",self.course)
sui =student("4","lua","auraking",9)
sui.show_details()
globe = student("7","python","davis",13)
globe.show_details()

         
    