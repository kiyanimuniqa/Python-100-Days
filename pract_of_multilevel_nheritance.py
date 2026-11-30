class person:
    def __init__(self,name, age):
        self.name=name
        self.age= age
    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class employee(person):
    def __init__(self,name,age,salary):
        person .__init__(self,name,age)
        self.salary= salary
    def show_details(self):
        person.show_details(self)
        print(f"Salary: {self.salary}")

class manager(employee):
    def __init__(self,name,age,salary,department):
        employee .__init__(self,name,age,salary)
        self.department= department
    def show_details(self):
        employee.show_details(self)
        print(f"Department: {self.department}")
m= manager("MUNIQA",19,100000,"AI")
m.show_details()

