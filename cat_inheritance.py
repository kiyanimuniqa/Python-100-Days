#parent classs
class animal:
    def __init__(self,name,species):
        self.name=name
        self.species=species
    def make_sound(self):
        print("sound made by the animal")

#child classs
class cat(animal):
    def __init__(self,name,color,age):
        #calling the parent class
        animal.__init__(self,name,species="cat")
        self.color=color
        self.age=age
        self.lives=9
        self. is_sleeping = False
#overriding changing parents function
    def make_sound(self):
        print(f"{self.name} says MEOWWWWW !")
    
    def sleep(self):
        self .is_sleeping= True
        print(f"{self.name} is sleeping for 16 hours !!")
    
    def wakeup(self):
        self .is_sleeping = False
        print(f"{self.name} wokeup and is ready to play !")
    
    def climb_tree(self):
        print(f"{self.name} quickly climbed the tree !")
    
    def hunt_mouse(self):
        print(f"{self.name} chased the mouse and cought it !")
    
    def lose_a_life(self):
        self.lives -=1
        print(f" Oh no ! {self.name } lost 1 life. Lives left:{self.lives}")

    def show_profile(self):
        print(f"Name:{self.name}, color:{self.color},age:{self.age}, lives:{self.lives}")
    

 #testing the cat only
c= cat("MIMI", "white", 4)
c.show_profile()
c.make_sound()
c.climb_tree()
c.hunt_mouse()
c.sleep()
c.lose_a_life()



