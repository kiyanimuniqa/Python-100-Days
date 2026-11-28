class bird:
    def __init__(self,name,species,color):
        self.name=name
        self.species=species
        self.color=color
    def make_sound(self):
        print("Sound made by the animal")

#child class
class  parrot(bird):
    def __init__(self,name,color, can_fly):
        
    #calling the parent class
       bird.__init__(self,name,species="parrot",color=color)
       self.color=color
       self.can_fly=can_fly
       self.is_flying=False
    #overriding changing the parent fucnttion
    def  make_sound(self):
        print(f"{self.name}  says CHIRP CHIRP !!")

#new methods only bird can do these:

    def fly(self):
        if self.can_fly==True:
            self .is_flying = True
            print(f"{self.name} is flying in the high sky !")
        else:
            print(f"{self.name} cannot fly !")
    def land(self):
        self.is_flying=False
        print(f"{self.name} landed safely!")
    def eat_worm(self):
        print(f"{self.name} ate by a yummy worm !")

#Testing the child class
b1=parrot("Chippry","yellow", True)
b2=parrot("Pengu", "black",False)
b1.make_sound()
b1.fly()
b1.land()
b1.eat_worm()
b2.make_sound()
b2.fly()

        
    