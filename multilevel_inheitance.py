#parent classs
class animal:
    def __init__(self,name,species):
        self.name= name
        self.species= species
        #creating a function to show details
    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Species: {self.species}")

#child class of animal
class dog(animal):
    def __init__(self,name,breed):
        animal .__init__(self,name,species= "dog")
        #override the parent class
        self.breed = breed   
        #create a function to show details 
    def show_details(self):
        animal.show_details(self)
        print(f"Breed:{self.breed}")

#child class of dog
class goldenretriver(dog):
    def __init__(self,name,color):
        dog .__init__(self,name,breed="golden retiver")
        self.color= color
    
    def show_details(self):
        dog.show_details(self)
        print(f"Color:{self.color}")

o=goldenretriver("Tommy","Black")
o.show_details()
