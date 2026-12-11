class student:
    school = "abu dhabi school"
    def __init__(self,name,age,grade):
        self.name = name
        self.age = age
        self.grade = grade
st1 =student("david ","6th",11)
st2 =student(" luffy ","8th",13)
st3 =student(" gojo ","12th",26 )
print("name:",st1.name,"age:",st1.age,"grade:",st1.grade)
print("name:",st2.name,"age:",st2.age,"grade:",st2.grade)
print("name:",st3.name,"age:",st3.age,"grade:",st3.grade)