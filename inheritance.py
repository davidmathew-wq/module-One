class Familymember:
    def __init__(self,eye_color,height_cm):
        self.eye_color = eye_color 
        self.height_cm = height_cm
    def show_trails(self):
            print("Eye color:", self.eye_color)
            print("height (cm):",self.height_cm)
class Kid(Familymember):
    def __init__(self,name,age,eye_color,height_cm):
         self.name = name
         self.age = age
         super().__init__(eye_color,height_cm)
    def show_trails(self):
              print("name:",self.name)
              print("age:",self.age)
              super().show_trails()
    def favorite_hobby(self, hobby):
                   print(self.name, "loves",hobby)
Child = Kid("Maya", 10, "brown", 140)
Child.show_trails()
Child.favorite_hobby("painting")
print("Is Kid a subclass of familymember?", issubclass(Kid,Familymember))

        