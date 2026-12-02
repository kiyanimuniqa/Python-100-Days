#parent class
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

#child class
class student(person):
    def __init__(self,name,age,roll_no):
        person .__init__(self,name,age)
        self.roll_no= roll_no
    def show_details(self):
        person.show_details(self)
        print(f"Roll_no: {self.roll_no}")

# child class
class teacher(person):
    def __init__(self,name,age,subject):
        person.__init__(self,name,age)
        self.subject=subject
    def show_details(self):
        person.show_details(self)
        print(f"Subject: {self.subject}")

a=teacher("Muniqa Kiyani",20,"Programming Fundamentals")
a.show_details()