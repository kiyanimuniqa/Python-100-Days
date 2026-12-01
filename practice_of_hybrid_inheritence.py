#parent class
class person:
    def __init__(self,name): #use constructor
        self.name=name
        
    def show_details(self):  #use method
        print(f"Name: {self.name}")
    

#child class of a parent
class student(person):
    def __init__(self,name,roll_no):  #use constructor
        person .__init__(self,name)  #calling the parent function
        self.roll_no= roll_no  #overriding the parent class
    def show_details(self):
        person.show_details(self)
        print(f"roll_no:{self.roll_no}")  
    
    
#child class of a parent class
class teacher(person):
    def __init__(self,name, subject):
        person.__init__(self,name)
        self.subject=subject
        def show_details(self):
            person .show_details(self)
            print(f"Subject:{self.subject}")

#child class of a parent :
class TeachingAssistant(student,teacher):
    def __init__(self,name,roll_no,subject,duty):
        student .__init__(self,name,roll_no)
        teacher .__init__(self,name,subject)
        self.duty=duty
    def show_details(self):
        student.show_details(self)
        print(f"subject: {self.subject}")
        print(f"Duty: {self.duty}")

a=TeachingAssistant("Muniqa",47767,"Programming Fundamentals", "AI Engineer")
a.show_details()
    
    



